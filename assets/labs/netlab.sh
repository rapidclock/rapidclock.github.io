#!/usr/bin/env bash
# netlab: a small office, two internet providers and a data centre, on one
# Linux machine. Every "computer" is a network namespace: it has its own
# interfaces, addresses, routes and firewall, and shares nothing else.
#
#   sudo ./netlab.sh up                build the network
#   sudo ./netlab.sh map               draw it
#   sudo ./netlab.sh run laptop CMD    run one command on a machine
#   sudo ./netlab.sh shell laptop      open a shell on a machine
#   sudo ./netlab.sh check             test everything, and say what fails
#   sudo ./netlab.sh reach             who can ping whom, as a table
#   sudo ./netlab.sh break             hide a random fault for you to find
#   sudo ./netlab.sh break mtu         cause a fault by name (list: faults)
#   sudo ./netlab.sh reveal            say what is broken
#   sudo ./netlab.sh fix               put everything back
#   sudo ./netlab.sh restart nginx     start, stop, reload or restart a server
#                                      program: named, dnsmasq, nginx, sshd,
#                                      and those that a scene brings along
#   sudo ./netlab.sh extra NAME        add a small extra network (list: extras)
#   sudo ./netlab.sh down              remove the network
#
# Needs: iproute2, nftables, openssl, bind9, dnsmasq, nginx, openssh-server.
# Some extras need more, and say so: wifi (iw, hostapd, wpasupplicant),
# ospf and bgp (frr), quic (python3-aioquic), ftp (vsftpd), share (samba,
# smbclient, nfs-kernel-server), mail (postfix), watch (snmpd, snmp, rsyslog,
# chrony, softflowd, nfdump), balancer (haproxy), tunnel (wireguard-tools),
# pair (keepalived), proxy (squid-openssl).
# The scenes of the security lessons are in netguard.sh, beside this file.
# It touches nothing outside its namespaces, /run/netlab and /etc/netns, with
# three exceptions. While the lab is up, the kernel may write the log lines of
# the lab's firewalls into its log (net.netfilter.nf_log_all_netns). "extra
# wifi" loads the kernel's simulated radios (mac80211_hwsim) until down. And
# "extra share" loads the kernel's NFS server (nfsd), which then stays loaded.
# On a Mac, run it inside any Linux virtual machine.
set -euo pipefail

RUN=/run/netlab
HOSTS="laptop desk phone files gw isp1 isp2 web dns"
SWITCHES="sw1 sw2 sw3"

# Every machine of the lab trusts the lab's own certificate authority, as the
# machines of a company trust the company's. curl, openssl and Python read
# the name of the file with the trusted authorities from these two variables.
export CURL_CA_BUNDLE=$RUN/tls/ca.crt SSL_CERT_FILE=$RUN/tls/ca.crt

# The scenes of the security lessons are in a second file beside this one,
# netguard.sh. It brings more extras, each with faults of its own.
GUARD=$(dirname "$(readlink -f "$0")")/netguard.sh
GUARD_EXTRAS="" GUARD_SERVICES=""
# shellcheck source=/dev/null
[ ! -f "$GUARD" ] || . "$GUARD"
one_of() { case " $2 " in *" $1 "*) ;; *) return 1 ;; esac; }

say() { printf '%s\n' "$*"; }
die() { printf 'netlab: %s\n' "$*" >&2; exit 1; }
on() { local ns=$1; shift; ip netns exec "$ns" "$@"; }

# Ubuntu confines some servers to their usual folders (AppArmor). The lab's
# files live elsewhere, so its own copies run without that profile.
unconfined() {
  local ns=$1; shift
  if aa-enabled -q 2>/dev/null; then on "$ns" aa-exec -p unconfined -- "$@"; else on "$ns" "$@"; fi
}

# ---------------------------------------------------------------- cables

# cable A IF_A MAC_A  B IF_B MAC_B: a virtual cable between two machines.
cable() {
  ip link add "nl-a" type veth peer name "nl-b"
  ip link set "nl-a" netns "$1" name "$2"
  ip link set "nl-b" netns "$4" name "$5"
  [ "$3" = - ] || ip -n "$1" link set "$2" address "$3"
  [ "$6" = - ] || ip -n "$4" link set "$5" address "$6"
}

# plug HOST IF MAC SWITCH: a cable from a machine to a port on a switch.
# The port is named after the machine at the other end.
plug() {
  cable "$1" "$2" "$3" "$4" "$1" -
  ip -n "$4" link set "$1" master br0 up
}

# address HOST IF V4 V6: turn an interface on and give it its addresses.
address() {
  ip -n "$1" link set "$2" up
  ip -n "$1" address add "$3" dev "$2"
  ip -n "$1" address add "$4" dev "$2" nodad
}

# machine NAME...: new, empty computers.
machine() {
  local h
  for h in "$@"; do
    ip netns add "$h"
    ip -n "$h" link set lo up
    # Addresses are given by hand, so no machine listens to the routers'
    # IPv6 advertisements. And no machine checks whether it knows a way back
    # to a packet's sender before it passes the packet on. Ubuntu switches
    # that check on (rp_filter=2), and then a provider's router would hide
    # what two of the faults are there to show.
    on "$h" sysctl -qw net.ipv6.conf.all.accept_ra=0 net.ipv6.conf.default.accept_ra=0 \
      net.ipv4.conf.all.rp_filter=0 net.ipv4.conf.default.rp_filter=0 net.ipv4.conf.lo.rp_filter=0
    mkdir -p "/etc/netns/$h"
    printf '%s\n' "$h" >> $RUN/machines
  done
}

# switch NAME...: plain learning switches, with no addresses of their own
# and no spanning tree.
switch() {
  local h
  for h in "$@"; do
    machine "$h"
    ip -n "$h" link add br0 type bridge stp_state 0 mcast_snooping 0
    ip -n "$h" link set br0 up
  done
}

build_network() {
  local h
  # shellcheck disable=SC2086
  machine $HOSTS
  # shellcheck disable=SC2086
  switch $SWITCHES
  # The phone is the one machine that takes its addresses from the network:
  # IPv6 from the router's advertisements, IPv4 from DHCP when you ask.
  on phone sysctl -qw net.ipv6.conf.default.accept_ra=1

  # The office. Desks on one network, the file server on another.
  plug laptop eth0 02:00:00:00:10:20 sw1
  plug desk   eth0 02:00:00:00:10:30 sw1
  plug phone  eth0 02:00:00:00:10:40 sw1
  plug gw     eth0 02:00:00:00:10:01 sw1
  plug files  eth0 02:00:00:00:20:05 sw2
  plug gw     eth1 02:00:00:00:20:01 sw2
  address laptop eth0 192.168.10.20/24 2001:db8:10::20/64
  address desk   eth0 192.168.10.30/24 2001:db8:10::30/64
  address gw     eth0 192.168.10.1/24  2001:db8:10::1/64
  address files  eth0 192.168.20.5/24  2001:db8:20::5/64
  address gw     eth1 192.168.20.1/24  2001:db8:20::1/64
  # The phone has just walked in: its cable is in but its interface is off.

  # The access line, and the link between the two providers.
  cable gw eth2 02:00:00:00:71:02 isp1 eth0 02:00:00:00:71:01
  address gw   eth2 203.0.113.2/29 2001:db8:ff::2/64
  address isp1 eth0 203.0.113.1/29 2001:db8:ff::1/64
  cable isp1 eth1 02:00:00:00:51:01 isp2 eth0 02:00:00:00:51:02
  address isp1 eth1 198.51.100.1/30 2001:db8:fe::1/64
  address isp2 eth0 198.51.100.2/30 2001:db8:fe::2/64

  # The data centre.
  plug isp2 eth1 02:00:00:00:02:01 sw3
  plug web  eth0 02:00:00:00:02:80 sw3
  plug dns  eth0 02:00:00:00:02:53 sw3
  address isp2 eth1 192.0.2.1/24   2001:db8:80::1/64
  address web  eth0 192.0.2.80/24  2001:db8:80::80/64
  address dns  eth0 192.0.2.53/24  2001:db8:80::53/64
  for h in 101 102 103; do ip -n dns address add "192.0.2.$h/24" dev eth0; done

  # Routes. A host needs its own network and one way out. A router needs more.
  for h in laptop desk; do
    ip -n $h route add default via 192.168.10.1
    ip -n $h -6 route add default via 2001:db8:10::1
  done
  ip -n files route add default via 192.168.20.1
  ip -n files -6 route add default via 2001:db8:20::1
  ip -n gw route add default via 203.0.113.1
  ip -n gw -6 route add default via 2001:db8:ff::1
  ip -n isp1 route add 192.0.2.0/24 via 198.51.100.2
  ip -n isp1 -6 route add 2001:db8:80::/64 via 2001:db8:fe::2
  ip -n isp1 -6 route add 2001:db8:10::/64 via 2001:db8:ff::2
  ip -n isp1 -6 route add 2001:db8:20::/64 via 2001:db8:ff::2
  # isp2 knows the office's public block. Nobody outside knows 192.168.x.x.
  ip -n isp2 route add 203.0.113.0/29 via 198.51.100.1
  ip -n isp2 -6 route add default via 2001:db8:fe::1
  for h in web dns; do
    ip -n $h route add default via 192.0.2.1
    ip -n $h -6 route add default via 2001:db8:80::1
  done
  for h in gw isp1 isp2; do
    on $h sysctl -qw net.ipv4.ip_forward=1 net.ipv6.conf.all.forwarding=1
  done

  # Distance and speed. The access line is 50 Mbit/s and 2 ms each way; the
  # providers are 9 ms apart. Needs the netem module; without it, no delay.
  ip netns exec gw   tc qdisc add dev eth2 root netem delay 2ms rate 50mbit limit 200 2>/dev/null || true
  ip netns exec isp1 tc qdisc add dev eth0 root netem delay 2ms rate 50mbit limit 200 2>/dev/null || true
  ip netns exec isp1 tc qdisc add dev eth1 root netem delay 9ms limit 1000 2>/dev/null || true
  ip netns exec isp2 tc qdisc add dev eth0 root netem delay 9ms limit 1000 2>/dev/null || true
}

# -------------------------------------------------------------- firewall

build_firewall() {
  on gw nft -f - <<'NFT'
table inet filter {
  chain forward {
    type filter hook forward priority filter; policy drop;
    ct state established,related accept
    ct state invalid drop
    iifname { "eth0", "eth1" } accept
    meta l4proto ipv6-icmp accept
    limit rate 5/second log prefix "gw-drop: "
  }
}
table ip nat {
  chain postrouting {
    type nat hook postrouting priority srcnat; policy accept;
    ip saddr 192.168.0.0/16 oifname "eth2" masquerade
  }
}
NFT
}

# -------------------------------------------------------------- services

start_services() {
  local h
  for h in $HOSTS; do
    printf '127.0.0.1 localhost\n::1 localhost\n' > "/etc/netns/$h/hosts"
  done
  # The office uses its router as DNS server; the router asks the real one.
  for h in laptop desk; do printf 'nameserver 192.168.10.1\nsearch harbor.internal\n' > "/etc/netns/$h/resolv.conf"; done
  printf 'nameserver 192.168.20.1\nsearch harbor.internal\n' > /etc/netns/files/resolv.conf
  : > /etc/netns/phone/resolv.conf
  for h in gw isp1 isp2 web dns; do printf 'nameserver 192.0.2.53\n' > "/etc/netns/$h/resolv.conf"; done

  dns_files; router_files; web_files; ssh_files
  for h in $SERVICES; do
    if command -v "$(program "$h")" >/dev/null; then
      service start "$h" >/dev/null 2>&1 || say "$h did not start"
    else
      say "$h is not installed: the lab runs without it"
    fi
  done
}

# The four server programs of the lab. Each is started by hand, with its
# settings in $RUN, so the copies that your system may run are not touched.
SERVICES="named dnsmasq nginx sshd"
# And those that an extra brings along: vsftpd on web, smbd and nfs on files,
# two mail servers, mail-office on files and mail-harbor on web, what watches
# the network: snmpd on gw, rsyslogd and chronyd on files, and two balancers
# on web, balancer (a second nginx) and haproxy, with three shops behind them.
# "tunnel" is no program: it is a WireGuard tunnel between laptop and web.
# keepalived1 and keepalived2 run on router1 and router2 of the extra "pair",
# and squid, the proxy of the extra "proxy", runs on files. front, app and data
# are the three programs of the extra "cloud", and "cloud" itself is no program:
# reload cloud puts the cloud's settings into force.
EXTRA_SERVICES="vsftpd smbd nfs mail-office mail-harbor snmpd rsyslogd chronyd balancer haproxy shop-a shop-b shop-c tunnel keepalived1 keepalived2 squid front app data cloud"

program() { if [ "$1" = sshd ]; then command -v sshd || echo sshd; else echo "$1"; fi; }

# service start|stop|reload|restart NAME: what "systemctl" does on a server.
service() {
  local what=$1 name=$2 pid tries=0 h
  if [ "$name" = tunnel ]; then tunnel "$what"; return; fi
  if one_of "$name" "$GUARD_SERVICES"; then guard_service "$what" "$name"; return; fi
  if [ "$name" = cloud ]; then
    [ -d $RUN/cloud ] || die "it is not here yet. First: $0 extra cloud"
    [ "$what" = reload ] || die "the cloud is not a program. After a change of its settings: $0 reload cloud"
    on vpc python3 $RUN/cloud/cloud.py $RUN/cloud/cloud.conf || die "the cloud keeps its old settings"
    return
  fi
  case $name in
    named)   pid=$RUN/named/pid ;;
    dnsmasq) pid=$RUN/dnsmasq.pid ;;
    nginx)   pid=$RUN/nginx.pid ;;
    sshd)    pid=$RUN/ssh/pid ;;
    vsftpd)  pid=$RUN/ftp/pid ;;
    smbd)    pid=$RUN/share/samba/smbd.pid ;;
    nfs)     pid=$RUN/share/nfs.pid ;;
    snmpd|rsyslogd|chronyd) pid=$RUN/watch/$name.pid ;;
    balancer|haproxy|shop-[abc]) pid=$RUN/lb/$name.pid ;;
    keepalived[12]) pid=$RUN/pair/$name.pid ;;
    squid)   pid=$RUN/proxy/squid.pid ;;
    front|app|data) pid=$RUN/cloud/$name.pid ;;
    mail-*)  pid=$RUN/mail/pid
             case $name in mail-office) h=files ;; mail-harbor) h=web ;; *) die "no service called '$name'" ;; esac ;;
    *)       die "no service called '$name'. There are: $SERVICES, and with an extra: $EXTRA_SERVICES $GUARD_SERVICES" ;;
  esac
  if [ ! -d "${pid%/*}" ]; then
    case $name in vsftpd) name="extra ftp" ;; mail-*) name="extra mail" ;;
      smbd|nfs) name="extra share" ;; balancer|haproxy|shop-*) name="extra balancer" ;;
      keepalived*) name="extra pair" ;; squid) name="extra proxy" ;; front|app|data) name="extra cloud" ;;
      *) name="extra watch" ;; esac
    die "it is not here yet. First: $0 $name"
  fi
  if [ -n "${h:-}" ]; then
    # Postfix brings its own command for all four.
    [ "$what" = restart ] && { service stop "$name"; what=start; }
    MAIL_CONFIG=$RUN/mail/$h on $h postfix "$what" > $RUN/mail/said 2>&1 || die "$(cat $RUN/mail/said)"
    return
  fi
  case $what in
    start)
      [ ! -s "$pid" ] || ! kill -0 "$(cat "$pid")" 2>/dev/null || die "$name is running already"
      case $name in
        named)   unconfined dns named -c $RUN/named/named.conf ;;
        dnsmasq) unconfined gw dnsmasq -C $RUN/dnsmasq.conf ;;
        nginx)   on web nginx -c $RUN/nginx.conf ;;
        sshd)    on files "$(program sshd)" -f $RUN/ssh/sshd_config -E $RUN/ssh/log ;;
        vsftpd)  (exec ip netns exec web setsid vsftpd $RUN/ftp/vsftpd.conf) < /dev/null > $RUN/ftp/errors 2>&1 &
                 echo $! > "$pid"; sleep 0.5
                 kill -0 "$(cat "$pid")" 2>/dev/null || die "vsftpd did not start: $(cat $RUN/ftp/errors)" ;;
        snmpd)   MIBS='' SNMP_PERSISTENT_DIR=$RUN/watch/snmp on gw snmpd -C -c $RUN/watch/snmpd.conf -p "$pid" -Lf $RUN/watch/snmpd.log ;;
        rsyslogd) unconfined files rsyslogd -f $RUN/watch/rsyslog.conf -i "$pid" ;;
        chronyd) unconfined files chronyd -x -u root -f $RUN/watch/chrony-files.conf ;;
        smbd)    unconfined files smbd -D -s $RUN/share/smb.conf ;;
        balancer) on web nginx -c $RUN/lb/nginx.conf ;;
        front)   on front nginx -c $RUN/cloud/front.conf ;;
        app|data) (cd $RUN/cloud; exec ip netns exec "$name" setsid python3 "$name.py" "$name.conf") < /dev/null >> "$RUN/cloud/$name.log" 2>&1 &
                 echo $! > "$pid"
                 while [ -z "$(on "$name" ss -Hltn)" ] && kill -0 $! 2>/dev/null && [ $tries -lt 50 ]; do sleep 0.2; tries=$((tries + 1)); done
                 kill -0 "$(cat "$pid")" 2>/dev/null || die "$name did not start: $(tail -n 3 "$RUN/cloud/$name.log")" ;;
        squid)   unconfined files squid -f $RUN/proxy/squid.conf 2> $RUN/proxy/said || die "squid did not start: $(cat $RUN/proxy/said)"
                 while [ -z "$(on files ss -Hltnp | grep squid)" ] && [ $tries -lt 75 ]; do sleep 0.2; tries=$((tries + 1)); done
                 [ $tries -lt 75 ] || die "squid did not start: $(tail -n 5 $RUN/proxy/cache.log)" ;;
        keepalived*) h=router${name#keepalived}
                 (exec ip netns exec "$h" setsid keepalived -n -l -f "$RUN/pair/$h.conf" --pid "$pid" --vrrp_pid "$RUN/pair/$h.vrrp") \
                   < /dev/null >> "$RUN/pair/$h.log" 2>&1 &
                 sleep 0.5; kill -0 $! 2>/dev/null || die "$name did not start: $(tail -n 5 "$RUN/pair/$h.log")" ;;
        haproxy) haproxy -c -q -f $RUN/lb/haproxy.cfg || die "haproxy did not start"
                 (exec ip netns exec web setsid haproxy -W -db -f $RUN/lb/haproxy.cfg) < /dev/null >> $RUN/lb/haproxy.log 2>> $RUN/lb/haproxy.errors &
                 echo $! > "$pid"; sleep 0.5
                 kill -0 "$(cat "$pid")" 2>/dev/null || die "haproxy did not start: $(tail -n 5 $RUN/lb/haproxy.errors)" ;;
        shop-*)  (cd "$RUN/lb/$name"; exec ip netns exec "$name" setsid python3 ../shop.py "$name") < /dev/null >> "$RUN/lb/$name/log" 2>&1 &
                 echo $! > "$pid"
                 while [ -z "$(on "$name" ss -Hltn sport = :8000)" ] && [ $tries -lt 25 ]; do sleep 0.2; tries=$((tries + 1)); done ;;
        nfs)     nfs_start; echo $! > "$pid"; sleep 1
                 kill -0 "$(cat "$pid")" 2>/dev/null || die "nfs did not start: $(cat $RUN/share/nfs.log)" ;;
      esac ;;
    stop)
      if [ "$name" = nfs ] && [ -s "$pid" ]; then (in_nfs rpc.nfsd 0) 2>/dev/null || true; fi
      [ -s "$pid" ] && kill "$(cat "$pid")" 2>/dev/null || { say "$name was not running"; return 0; }
      while [ -e "$pid" ] && kill -0 "$(cat "$pid" 2>/dev/null)" 2>/dev/null && [ $tries -lt 15 ]; do
        sleep 0.2; tries=$((tries + 1))
      done ;;
    reload)
      # Like a careful administrator: test the new settings first. A program
      # that is told to read broken settings keeps the old ones, silently.
      case $name in
        named)   named-checkconf -z $RUN/named/named.conf >/dev/null || {
                   named-checkconf -z $RUN/named/named.conf | grep -v ': loaded serial' || true
                   die "named keeps its old settings"; } ;;
        nginx)   nginx -t -q -c $RUN/nginx.conf || die "nginx keeps its old settings" ;;
        sshd)    "$(program sshd)" -t -f $RUN/ssh/sshd_config || die "sshd keeps its old settings" ;;
        smbd)    testparm -s $RUN/share/smb.conf > /dev/null 2>&1 || die "smbd keeps its old settings (see: testparm $RUN/share/smb.conf)" ;;
        nfs)     cat $RUN/share/exports > /etc/netns/files/exports; in_nfs exportfs -r; return ;;
        keepalived*) h=router${name#keepalived}
                 on "$h" keepalived -t -f "$RUN/pair/$h.conf" 2>&1 || die "$name keeps its old settings" ;;
        balancer) nginx -t -q -c $RUN/lb/nginx.conf || die "the balancer keeps its old settings" ;;
        front)   nginx -t -q -c $RUN/cloud/front.conf || die "front keeps its old settings" ;;
        squid)   squid -k parse -f $RUN/proxy/squid.conf > $RUN/proxy/said 2>&1 || { grep -iE 'error|fatal|bungled|unrecognized' $RUN/proxy/said || true; die "squid keeps its old settings"; } ;;
        haproxy) haproxy -c -q -f $RUN/lb/haproxy.cfg || die "haproxy keeps its old settings"
                 [ -s "$pid" ] && kill -USR2 "$(cat "$pid")" || die "haproxy is not running"
                 return ;;
        vsftpd|rsyslogd|chronyd|shop-*|app|data) die "$name reads its settings only when it starts: use restart" ;;
        dnsmasq) say "dnsmasq forgets what it has cached, but reads its settings only when it starts: use restart for those" ;;
      esac
      [ -s "$pid" ] && kill -HUP "$(cat "$pid")" || die "$name is not running"
      # Squid closes its doors while it reads, and opens them again a second
      # or two later.
      if [ "$name" = squid ]; then
        sleep 1
        while [ -z "$(on files ss -Hltnp | grep squid)" ] && [ $tries -lt 50 ]; do sleep 0.2; tries=$((tries + 1)); done
      fi ;;
    restart) service stop "$name" >/dev/null; service start "$name" ;;
  esac
}

# The NFS server is a part of the kernel, and its helpers keep their notes in
# /var/lib/nfs. Those of the lab see the lab's own folder there. They run in a
# world of their own, and in_nfs runs a command in the same one.
nfs_start() {
  cat $RUN/share/exports > /etc/netns/files/exports
  # shellcheck disable=SC2016
  (exec ip netns exec files setsid sh -c 'mount --bind "$1" /var/lib/nfs && mount -t nfsd nfsd /proc/fs/nfsd &&
    exportfs -r && rpc.nfsd -N 3 -G 10 -L 10 4 && { echo Y > /proc/fs/nfsd/v4_end_grace || true; } &&
    exec rpc.mountd -F -N 3' sh $RUN/share/nfs) < /dev/null > $RUN/share/nfs.log 2>&1 &
}
in_nfs() {
  local pid; pid=$(cat $RUN/share/nfs.pid)
  [ "/proc/$pid/ns/net" -ef /run/netns/files ] || die "nfs is not running"
  nsenter -t "$pid" -m -n "$@"
}

ftp_files() {
  mkdir -p $RUN/ftp/pub/scans $RUN/ftp/empty
  printf 'welcome aboard\n' > $RUN/ftp/pub/readme.txt
  chown ftp $RUN/ftp/pub/scans
  cat > $RUN/ftp/vsftpd.conf <<C
# On a server of your own: /etc/vsftpd.conf
listen=YES
listen_ipv6=NO
background=NO
anonymous_enable=YES
local_enable=NO
write_enable=YES
anon_upload_enable=YES
anon_root=$RUN/ftp/pub
secure_chroot_dir=$RUN/ftp/empty
pasv_min_port=50000
pasv_max_port=50009
connect_timeout=5
accept_timeout=20
xferlog_enable=YES
log_ftp_protocol=YES
vsftpd_log_file=$RUN/ftp/log
C
}

# mail_server MACHINE NAME DOMAIN PERSON NUMBER: the settings of one mail server.
mail_server() {
  local d=$RUN/mail/$1 q=$RUN/mail/work-$1
  mkdir -p "$d" "$q/queue" "$q/data"
  chown postfix "$q/data"
  cat > "$d/main.cf" <<C
# On a server of your own: /etc/postfix/main.cf
compatibility_level = 3.6
queue_directory = $q/queue
data_directory = $q/data
maillog_file = $d/log
maillog_file_prefixes = /run
inet_protocols = ipv4
myhostname = $2
# Whose mail do I put into boxes here, and where are the boxes?
mydestination =
alias_maps =
virtual_mailbox_domains = $3
virtual_mailbox_base = $RUN/mail/boxes
virtual_mailbox_maps = inline:{ { $4@$3 = $4/ } }
virtual_uid_maps = static:$5
virtual_gid_maps = static:$5
# Encrypt if the other side can.
smtp_tls_security_level = may
smtpd_tls_security_level = may
smtpd_tls_cert_file = $RUN/tls/site.crt
smtpd_tls_key_file = $RUN/tls/site.key
C
  cat > "$d/master.cf" <<C
smtp       inet  n - n - -   smtpd
pickup     unix  n - n 60 1  pickup
cleanup    unix  n - n - 0   cleanup
qmgr       unix  n - n 300 1 qmgr
tlsmgr     unix  - - n 1000? 1 tlsmgr
rewrite    unix  - - n - -   trivial-rewrite
bounce     unix  - - n - 0   bounce
defer      unix  - - n - 0   bounce
trace      unix  - - n - 0   bounce
verify     unix  - - n - 1   verify
flush      unix  n - n 1000? 0 flush
proxymap   unix  - - n - -   proxymap
smtp       unix  - - n - -   smtp
relay      unix  - - n - -   smtp
showq      unix  n - n - -   showq
error      unix  - - n - -   error
retry      unix  - - n - -   error
discard    unix  - - n - -   discard
virtual    unix  - n n - -   virtual
anvil      unix  - - n - 1   anvil
scache     unix  - - n - 1   scache
postlog    unix-dgram n - n - 1 postlogd
spf        unix  - n n - 0   spawn user=nobody argv=/usr/bin/python3 $RUN/mail/spf.py
C
}

mail_files() {
  mkdir -p $RUN/mail/boxes/ann $RUN/mail/boxes/bob
  chown 5001:5001 $RUN/mail/boxes/ann
  chown 5002:5002 $RUN/mail/boxes/bob
  mail_server files mail.office.example office.example bob 5002
  printf '# Who may send mail through me to anywhere? The office.\nmynetworks = 127.0.0.0/8 192.168.0.0/16\n' >> $RUN/mail/files/main.cf
  mail_server web mail.harbor.example harbor.example ann 5001
  printf '%s\n' '# Mail for strangers? Only from myself. And whose name may this address use?' \
    'mynetworks = 127.0.0.0/8' \
    'smtpd_relay_restrictions = permit_mynetworks, reject_unauth_destination' \
    'smtpd_recipient_restrictions = reject_unauth_destination, reject_unlisted_recipient, check_policy_service unix:private/spf' >> $RUN/mail/web/main.cf
  cat > $RUN/mail/spf.py <<'PY'
# The mail server asks this program whether an address may send for a domain.
# It gets lines like "sender=bob@office.example", and answers with an action.
import subprocess, sys
from ipaddress import ip_address, ip_network


def dig(name, kind):
    found = subprocess.run(["dig", "+short", "+time=2", name, kind], capture_output=True, text=True)
    return [line.replace('" "', "").strip('"') for line in found.stdout.splitlines()]


def spf(domain, ip, depth=0):
    rules = [text for text in dig(domain, "TXT") if text.startswith("v=spf1")]
    if len(rules) != 1 or depth > 5:
        return "none" if not rules else "permerror"
    for word in rules[0].split()[1:]:
        verdict = {"-": "fail", "~": "softfail", "?": "neutral"}.get(word[0], "pass")
        kind, _, value = word.lstrip("+-~?").partition(":")
        if kind == "ip4":
            known = ip_address(ip) in ip_network(value, strict=False)
        elif kind == "a":
            known = ip in dig(value or domain, "A")
        elif kind == "mx":
            known = any(ip in dig(line.split()[1], "A") for line in dig(value or domain, "MX"))
        elif kind == "include":
            known = spf(value, ip, depth + 1) == "pass"
        else:
            known = kind == "all"
        if known:
            return verdict
    return "neutral"


ask = {}
for line in sys.stdin:
    if line.strip():
        key, _, value = line.rstrip("\n").partition("=")
        ask[key] = value
        continue
    ip, domain = ask.get("client_address", ""), ask.get("sender", "").rpartition("@")[2]
    verdict = spf(domain, ip) if domain else "none"
    if verdict == "fail":
        print(f"action=550 5.7.23 SPF: {ip} may not send mail for {domain}\n", flush=True)
    else:
        print(f"action=PREPEND Received-SPF: {verdict} ({domain}, from {ip})\n", flush=True)
    ask = {}
PY
  # The sender's domain needs an owner in DNS, too.
  printf 'office.example.   IN NS  ns1.harbor.example.\n' >> $RUN/named/example.zone
  # shellcheck disable=SC2016
  printf '%s\n' '$TTL 30' '@       IN SOA ns1.harbor.example. hostmaster 2026120101 3600 900 604800 30' \
    '@       IN NS  ns1.harbor.example.' '@       IN MX  10 mail' '@       IN TXT "v=spf1 ip4:203.0.113.2 -all"' \
    '_dmarc  IN TXT "v=DMARC1; p=none; rua=mailto:postmaster@office.example"' 'mail    IN A   203.0.113.2' > $RUN/named/office.zone
  sed -i 's/zone "harbor.example" {/zone "office.example" { type primary; file "office.zone"; }; &/' $RUN/named/named.conf
  service restart named
}

watch_files() {
  local w=$RUN/watch
  mkdir -p $w/snmp $w/logs $w/flows
  cat > $w/snmpd.conf <<'C'
# On a device of your own: /etc/snmp/snmpd.conf
agentaddress udp:161
# The password, and who may use it.
rocommunity harbor 192.168.10.0/24
sysName gw
sysLocation the cupboard beside the kitchen
sysContact ann@office.example
C
  cat > $w/rsyslog.conf <<C
# On a server of your own: /etc/rsyslog.conf
module(load="imudp")
input(type="imudp" port="514")
template(name="PerSender" type="string" string="$w/logs/%fromhost-ip%.log")
template(name="Line" type="string" string="%timegenerated:::date-rfc3339% %syslogseverity-text% %syslogtag%%msg%\n")
*.* action(type="omfile" dynaFile="PerSender" template="Line")
C
  # Three time servers: files, dns, and one on web that lies. And the laptop,
  # which asks all three. None of them may set this computer's clock (-x).
  printf 'local stratum 3\nallow 192.168.0.0/16\ncmdport 0\nbindcmdaddress /\npidfile %s\n' $w/chronyd.pid > $w/chrony-files.conf
  printf 'local stratum 3\nallow all\ncmdport 0\nbindcmdaddress /\npidfile %s\n' $w/chrony-dns.pid > $w/chrony-dns.conf
  cat > $w/chrony-laptop.conf <<C
# On a computer of your own: /etc/chrony/chrony.conf
server 192.168.20.5 iburst minpoll 1 maxpoll 2
server 192.0.2.53 iburst minpoll 1 maxpoll 2
server 192.0.2.80 iburst minpoll 1 maxpoll 2
bindcmdaddress 127.0.0.1
bindcmdaddress /
pidfile $w/chrony-laptop.pid
C
  cat > $w/liar.py <<'PY'
# A time server whose clock is ten minutes fast.
import socket, struct, time

BEFORE_1970 = 2208988800                       # NTP counts from the year 1900


def stamp():
    now = time.time() + 600 + BEFORE_1970
    return struct.pack("!II", int(now), int(now % 1 * 2 ** 32))


s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("", 123))
while True:
    question, who = s.recvfrom(1024)
    came = stamp()
    s.sendto(struct.pack("!BBbbII4s", 0x24, 3, 1, -20, 0, 0, b"\x7f\x7f\x01\x01")
             + came + question[40:48] + came + stamp(), who)
PY
}

share_files() {
  local h
  mkdir -p $RUN/share/{plans,public,books,samba,nfs/v4recovery,nfs/sm}
  touch $RUN/share/nfs/{etab,rmtab}
  # Ann is user 5001 on the file server and on the laptop. On desk, the same
  # number belongs to Ben.
  for h in files laptop; do
    { cat /etc/passwd; echo "ann:x:5001:5001:Ann:/:/bin/sh"; echo "ben:x:5002:5002:Ben:/:/bin/sh"; } > "/etc/netns/$h/passwd"
  done
  { cat /etc/passwd; echo "ben:x:5001:5001:Ben:/:/bin/sh"; } > /etc/netns/desk/passwd
  printf 'Monday: paint the hull\n' > $RUN/share/plans/plan.txt
  printf 'salary: 4200\n' > $RUN/share/plans/ann.txt
  printf 'all well on board\n' > $RUN/share/public/report.txt
  printf 'fuel;1200\nrope;80\n' > $RUN/share/books/2026.csv
  chmod 777 $RUN/share/plans; chmod 600 $RUN/share/plans/ann.txt
  chown -R 5001:5001 $RUN/share/plans/ann.txt $RUN/share/books
  cat > $RUN/share/exports <<C
# Which folder, for whom, and what they may do. On a server of your own: /etc/exports
$RUN/share/plans 192.168.10.20(rw,sync,no_subtree_check,fsid=0)
C
  cat > $RUN/share/smb.conf <<C
# On a server of your own: /etc/samba/smb.conf
[global]
  server role = standalone server
  server string = files
  map to guest = Bad User
  disable netbios = yes
  smb ports = 445
  load printers = no
  printcap name = /dev/null
  disable spoolss = yes
  log file = $RUN/share/samba/log
  private dir = $RUN/share/samba
  lock directory = $RUN/share/samba
  state directory = $RUN/share/samba
  cache directory = $RUN/share/samba
  pid directory = $RUN/share/samba
  ncalrpc dir = $RUN/share/samba/ncalrpc
[public]
  comment = for everybody, only to read
  path = $RUN/share/public
  guest ok = yes
  read only = yes
[books]
  comment = only for Ann
  path = $RUN/share/books
  valid users = ann
  read only = no
C
}

# Two routers that share one address on each side (VRRP). router1 has the
# higher priority.
pair_files() {
  local n
  mkdir -p $RUN/pair
  for n in 1 2; do
    cat > $RUN/pair/router$n.conf <<C
vrrp_instance inside {
  interface lan
  virtual_router_id 10
  priority $((300 - n * 100))
  advert_int 1
  virtual_ipaddress {
    172.16.1.1/24
  }
}

vrrp_instance outside {
  interface wan
  virtual_router_id 20
  priority $((300 - n * 100))
  advert_int 1
  virtual_ipaddress {
    172.16.2.1/24
  }
}
C
  done
}

# The settings of a tunnel between the laptop and web, one file for each end,
# and a little web server for the company's machine db.
tunnel_files() {
  local a b
  mkdir -p $RUN/tunnel/laptop $RUN/tunnel/web $RUN/tunnel/www
  say "<h1>Harbor's stock list</h1>" > $RUN/tunnel/www/index.html
  ln -sf $RUN/www/big.bin $RUN/tunnel/www/big.bin
  cat > $RUN/tunnel/nginx.conf <<C
user root;
pid $RUN/tunnel/nginx.pid;
error_log $RUN/tunnel/error.log;
events { }
http {
  access_log $RUN/tunnel/access.log;
  server { listen 80; root $RUN/tunnel/www; }
}
C
  a=$(wg genkey); b=$(wg genkey)
  (umask 077
   cat > $RUN/tunnel/laptop/wg0.conf <<C
[Interface]
PrivateKey = $a
Address = 10.9.0.2/24

[Peer]
PublicKey = $(printf '%s' "$b" | wg pubkey)
Endpoint = 192.0.2.80:51820
AllowedIPs = 10.9.0.1/32, 10.20.0.0/16
PersistentKeepalive = 25
C
   cat > $RUN/tunnel/web/wg0.conf <<C
[Interface]
PrivateKey = $b
Address = 10.9.0.1/24
ListenPort = 51820

[Peer]
PublicKey = $(printf '%s' "$a" | wg pubkey)
AllowedIPs = 10.9.0.2/32
C
  )
}

# tunnel start|stop|reload|restart: both ends, and what the company needs so
# that its answers find the way back into the tunnel.
tunnel() {
  local h
  [ -d $RUN/tunnel ] || die "it is not here yet. First: $0 extra tunnel"
  case $1 in
    start)
      for h in web laptop; do
        [ ! -e "/run/netns/$h" ] || ! ip -n $h link show wg0 > /dev/null 2>&1 || die "$h has a card wg0 already. Remove it with: $0 run $h ip link del wg0"
      done
      for h in web laptop; do on $h wg-quick up $RUN/tunnel/$h/wg0.conf > /dev/null 2> $RUN/tunnel/said || die "$(cat $RUN/tunnel/said)"; done
      on web sysctl -qw net.ipv4.ip_forward=1
      ip -n core route replace 10.9.0.0/24 via 10.20.0.254 ;;
    stop)
      for h in web laptop; do ip -n $h link del wg0 2> /dev/null || true; done
      on web sysctl -qw net.ipv4.ip_forward=0
      ip -n core route del 10.9.0.0/24 2> /dev/null || true ;;
    *) tunnel stop; tunnel start ;;
  esac
}

# The cloud's settings, the program that puts them into force, and three small
# programs: front (nginx) asks app, and app asks data.
cloud_files() {
  mkdir -p $RUN/cloud/nginx
  cat > $RUN/cloud/cloud.conf <<'C'
# The settings of a small cloud. After every change: sudo ./netlab.sh reload cloud

#        name        addresses      route table   network ACL
subnet   public      10.50.1.0/24   rt-public     acl-open
subnet   private     10.50.2.0/24   rt-private    acl-open

#        route table destination    goes to
route    rt-public   0.0.0.0/0      internet-gateway
route    rt-private  0.0.0.0/0      nat-gateway

#        name        address        security group   public address
machine  front       10.50.1.10     sg-front         192.0.2.90
machine  natgw       10.50.1.5      sg-nat           192.0.2.95
machine  app         10.50.2.10     sg-app           -
machine  data        10.50.2.20     sg-data          -

# What may come in. Everything else is refused. Answers always pass, and
# everything may go out.
#        group       protocol  port   from
allow    sg-front    tcp       80     0.0.0.0/0
allow    sg-nat      all       all    10.50.0.0/16
allow    sg-app      tcp       8000   sg-front
allow    sg-data     tcp       5432   sg-app

# The lists at the borders of the subnets. The smallest number that fits
# decides. They know nothing of questions and answers.
#        list        number  direction  verdict  protocol  ports  other side
acl      acl-open    100     in         allow    all       all    0.0.0.0/0
acl      acl-open    100     out        allow    all       all    0.0.0.0/0
C
  cat > $RUN/cloud/cloud.py <<'C'
# cloud.py FILE: read the settings of the cloud and turn them into the rules of
# one Linux router. It runs inside the machine "vpc".
import ipaddress
import subprocess
import sys

FIELDS = {"subnet": 4, "route": 3, "machine": 4, "allow": 4, "acl": 7}
rows = {kind: [] for kind in FIELDS}


def stop(number, text):
    sys.exit(f"cloud.conf, line {number}: {text}")


for number, line in enumerate(open(sys.argv[1]), 1):
    words = line.split("#")[0].split()
    if not words:
        continue
    kind, *rest = words
    if kind not in FIELDS:
        stop(number, f"no setting is called '{kind}'. There are: {', '.join(FIELDS)}")
    if len(rest) != FIELDS[kind]:
        stop(number, f"'{kind}' needs {FIELDS[kind]} words after it, and here are {len(rest)}")
    rows[kind].append((number, *rest))

groups, home = {}, {}
for number, name, address, group, public in rows["machine"]:
    groups.setdefault(group, []).append(address)
    try:
        home[name] = next(s for s in rows["subnet"]
                          if ipaddress.ip_address(address) in ipaddress.ip_network(s[2]))
    except (ValueError, StopIteration):
        stop(number, f"{address} is in none of the subnets")
used = {s[3] for s in rows["subnet"]}
for table in sorted({r[1] for r in rows["route"]} - used):
    print(f"cloud.conf: note: no subnet uses the route table '{table}'", file=sys.stderr)
tables = {t: 100 + i for i, t in enumerate(sorted({s[3] for s in rows["subnet"]} | {r[1] for r in rows["route"]}))}
ways = {"internet-gateway": "via 192.0.2.1 dev wan onlink", "nat-gateway": "via 10.50.1.5 dev v-natgw onlink", "nowhere": None}


def match(protocol, port, number):
    if protocol == "all":
        return ""
    if protocol not in ("tcp", "udp", "icmp"):
        stop(number, f"'{protocol}' is no protocol. There are: all, tcp, udp, icmp")
    if port == "all" or protocol == "icmp":
        return f"ip protocol {protocol} "
    return f"{protocol} dport {port} "


def network(text, number):
    try:
        return str(ipaddress.ip_network(text))
    except ValueError as error:
        stop(number, str(error))


# The rules: first the lists of the subnets, which look at each packet alone,
# then the security groups, which remember connections.
refuse = 'limit rate 10/second log prefix "cloud REJECT "\n    drop'
lists = {}
for number, name, order, way, verdict, protocol, port, other in rows["acl"]:
    if way not in ("in", "out") or verdict not in ("allow", "deny") or not order.isdigit():
        stop(number, "I expect: LIST NUMBER in|out allow|deny PROTOCOL PORTS OTHER-SIDE")
    side = "saddr" if way == "in" else "daddr"
    rule = f"ip {side} {network(other, number)} {match(protocol, port, number)}" + ("return" if verdict == "allow" else "jump refuse")
    lists.setdefault((name, way), []).append((int(order), rule))
nft = ["table ip cloud { }", "delete table ip cloud", "table ip cloud {", f"  chain refuse {{\n    {refuse}\n  }}"]
for (_, name, addresses, table, acl) in rows["subnet"]:
    for way in ("in", "out"):
        rules = [r for _, r in sorted(lists.get((acl, way), []))]
        nft.append(f"  chain {name}-{way} {{\n    " + "\n    ".join([*rules, "jump refuse"]) + "\n  }")
nft.append("  chain borders {\n    type filter hook forward priority -10; policy accept;")
for (_, name, addresses, table, acl) in rows["subnet"]:
    nft.append(f"    ip saddr {addresses} ip daddr != {addresses} jump {name}-out")
    nft.append(f"    ip daddr {addresses} ip saddr != {addresses} jump {name}-in")
nft.append("  }")
for number, group, *_ in rows["allow"]:
    if group not in groups:
        stop(number, f"no machine has the security group '{group}'")
for group in groups:
    nft.append(f"  chain {group} {{")
    for number, _, protocol, port, source in [r for r in rows["allow"] if r[1] == group]:
        if source.startswith("sg-"):
            if source not in groups:
                stop(number, f"no machine has the security group '{source}'")
            source = "{ " + ", ".join(groups[source]) + " }"
        else:
            source = network(source, number)
        nft.append(f"    ip saddr {source} {match(protocol, port, number)}accept")
    nft.append("    jump refuse\n  }")
# After the address translation, so that a group sees who really asks. Whoever
# has no public address does not get through the internet gateway.
nft.append("  chain machines {\n    type filter hook postrouting priority 150; policy accept;\n    ct state established,related accept")
nft.append('    oifname "wan" ip saddr 10.50.0.0/16 drop')
for _, name, address, group, public in rows["machine"]:
    nft.append(f'    oifname "v-{name}" jump {group}')
nft.append("  }\n  chain arrive {\n    type nat hook prerouting priority dstnat;")
outside = [m for m in rows["machine"] if m[4] != "-"]
direct = {t for _, t, _, way in rows["route"] if way == "internet-gateway"}
doors = ["wan"] + [f"v-{m[1]}" for m in outside if home[m[1]][3] in direct]
for _, name, address, group, public in outside:
    nft.append(f'    iifname {{ {", ".join(doors)} }} ip daddr {public} dnat to {address}')
nft.append("  }\n  chain leave {\n    type nat hook postrouting priority srcnat;")
for _, name, address, group, public in outside:
    nft.append(f'    oifname "wan" ip saddr {address} snat to {public}')
    nft.append(f'    ct status dnat ip saddr {address} snat to {public}')
nft.append("  }\n  chain silence {\n    type filter hook output priority 0; policy accept;\n    ip protocol icmp drop\n  }\n}")

ip = []
for table, number in tables.items():
    ip.append(f"route flush table {number}")
    ip.append(f"route add blackhole default metric 9999 table {number}")
    ip.append(f"route add 10.50.0.0/16 dev gate table {number}")
    for _, name, address, *_ in rows["machine"]:
        ip.append(f"route add {address} dev v-{name} table {number}")
for number, table, target, way in rows["route"]:
    if way not in ways:
        stop(number, f"a route can lead to: {', '.join(ways)}")
    ip.append(f"route add {'blackhole ' if not ways[way] else ''}{network(target, number)} {ways[way] or ''} table {tables[table]}")
ip.append("rule flush")
ip.append("rule add lookup main priority 32766")
for _, name, *_ in rows["machine"]:
    ip.append(f"rule add iif v-{name} lookup {tables[home[name][3]]} priority 100")
for _, _, _, _, public in outside:
    ip.append(f"route replace {public} dev gate")
    ip.append(f"neigh replace proxy {public} dev wan")

# First a test, then everything at once.
text = "\n".join(nft) + "\n"
for test in (["-c"], []):
    done = subprocess.run(["nft", *test, "-f", "-"], input=text, text=True, capture_output=True)
    if done.returncode:
        sys.exit("cloud.conf: the rules make no sense:\n" + done.stderr)
for command in ip:
    done = subprocess.run(["ip", *command.split()], text=True, capture_output=True)
    if done.returncode and "flush table" not in command:
        sys.exit(f"cloud.conf: ip {command}: {done.stderr.strip()}")
subprocess.run(["conntrack", "-F"], capture_output=True)
C
  cat > $RUN/cloud/front.conf <<C
# On a server of your own: /etc/nginx/nginx.conf
user root;
pid $RUN/cloud/front.pid;
error_log $RUN/cloud/front-errors.log;
events { }
http {
  log_format chain '\$time_iso8601 id=\$request_id \$remote_addr "\$request" \$status total=\$request_time app=\$upstream_response_time';
  access_log $RUN/cloud/front.log chain;
  client_body_temp_path $RUN/cloud/nginx; proxy_temp_path $RUN/cloud/nginx; fastcgi_temp_path $RUN/cloud/nginx;
  uwsgi_temp_path $RUN/cloud/nginx; scgi_temp_path $RUN/cloud/nginx;
  server {
    listen 80;
    location / {
      proxy_pass http://10.50.2.10:8000;
      proxy_set_header X-Request-ID \$request_id;
      add_header X-Request-ID \$request_id always;
      proxy_connect_timeout 2s;
      proxy_read_timeout 6s;
    }
  }
}
C
  cat > $RUN/cloud/app.conf <<'C'
# The settings of app. After a change: sudo ./netlab.sh restart app
data     = 10.50.2.20:5432
patience = 4        # seconds that app waits for data
tries    = 1        # how often it asks before it gives up
places   = 8        # questions to data at the same time
line     = 1000     # how many may wait for a place. More are sent away at once
C
  cat > $RUN/cloud/data.conf <<'C'
# The settings of data. After a change: sudo ./netlab.sh restart data
listen   = 0.0.0.0:5432
thinks   = 0.02     # seconds for each question
places   = 4        # questions that it can work on at the same time
C
  cat > $RUN/cloud/app.py <<'C'
# app.py FILE: a small program in the middle. It gets GET /price/tea, asks the
# machine "data", and answers. For every question it writes one line.
import socket
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler
from socketserver import ThreadingTCPServer

settings = {}
for line in open(sys.argv[1]):
    name, sign, value = line.split("#")[0].partition("=")
    if sign:
        settings[name.strip()] = value.strip()
host, port = settings["data"].split(":")
patience, tries = float(settings["patience"]), int(settings["tries"])
places = threading.Semaphore(int(settings["places"]))
door = threading.Semaphore(int(settings["places"]) + int(settings["line"]))


def ask_data(number, what):
    with socket.create_connection((host, int(port)), timeout=patience) as line:
        line.settimeout(patience)
        line.sendall(f"{number} {what}\n".encode())
        answer = line.makefile().readline().strip()
    if not answer:
        raise ConnectionError("data has hung up")
    return answer


class App(BaseHTTPRequestHandler):
    def do_GET(self):
        number, start = self.headers.get("X-Request-ID", "-"), time.monotonic()
        code, text, waited, asked, attempt = 200, "", 0.0, 0.0, 0
        if self.path == "/health":
            text = "alive"
        elif not door.acquire(blocking=False):
            code, text = 503, "too many are waiting already"
        else:
            with places:
                waited = time.monotonic() - start
                for attempt in range(1, tries + 1):
                    begin = time.monotonic()
                    try:
                        text = ask_data(number, self.path.rsplit("/", 1)[-1])
                        code = 200 if text != "unknown" else 404
                        break
                    except OSError as error:
                        code, text = 503, f"no answer from data ({error})"
                    finally:
                        asked += time.monotonic() - begin
            door.release()
        total = time.monotonic() - start
        note = "" if code < 500 else f" {text}, tries={attempt}"
        print(f"{time.strftime('%H:%M:%S')} id={number} {self.path} {code} total={total:.3f} "
              f"queue={waited:.3f} data={asked:.3f}{note}", flush=True)
        try:
            self.send_response(code)
            self.end_headers()
            self.wfile.write((text + "\n").encode())
        except OSError:
            print(f"{time.strftime('%H:%M:%S')} id={number} front has hung up before the answer", flush=True)

    def log_message(self, *_):
        pass


ThreadingTCPServer.allow_reuse_address = True
ThreadingTCPServer.daemon_threads = True
ThreadingTCPServer.request_queue_size = 128
ThreadingTCPServer(("0.0.0.0", 8000), App).serve_forever()
C
  cat > $RUN/cloud/data.py <<'C'
# data.py FILE: a stand-in for a database. A question is one line, "NUMBER
# tea", and so is the answer. It can work on a few questions at a time, and
# the others have to wait.
import sys
import threading
import time
from socketserver import StreamRequestHandler, ThreadingTCPServer

PRICES = {"tea": "3.00", "soup": "7.50", "cake": "4.20"}
settings = {}
for line in open(sys.argv[1]):
    name, sign, value = line.split("#")[0].partition("=")
    if sign:
        settings[name.strip()] = value.strip()
host, port = settings["listen"].split(":")
places = threading.Semaphore(int(settings["places"]))


class Data(StreamRequestHandler):
    def handle(self):
        for line in self.rfile:
            start = time.monotonic()
            number, what = line.decode().split()
            with places:
                waited = time.monotonic() - start
                time.sleep(float(settings["thinks"]))
            total = time.monotonic() - start
            print(f"{time.strftime('%H:%M:%S')} id={number} {what} total={total:.3f} queue={waited:.3f}", flush=True)
            try:
                self.wfile.write((PRICES.get(what, "unknown") + "\n").encode())
            except OSError:
                print(f"{time.strftime('%H:%M:%S')} id={number} nobody waits for the answer any more", flush=True)


ThreadingTCPServer.allow_reuse_address = True
ThreadingTCPServer.daemon_threads = True
ThreadingTCPServer.request_queue_size = 128
ThreadingTCPServer((host, int(port)), Data).serve_forever()
C
}

# The proxy of the office. It runs as the user "proxy", as everywhere.
# Port 3128 passes TLS on unopened. Port 3129 opens it: it shows the visitor a
# certificate of its own, signed by the "Harbor Office Filter". Squid can only
# do that if it was built with OpenSSL.
proxy_files() {
  local filter='' maker
  mkdir -p $RUN/proxy
  if squid -v | grep -q with-openssl; then
    openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -days 30 -subj "/CN=Harbor Office Filter" \
      -addext basicConstraints=critical,CA:TRUE -addext keyUsage=critical,keyCertSign,cRLSign \
      -keyout $RUN/proxy/filter.key -out $RUN/proxy/filter.crt 2> /dev/null
    maker=$(dirname "$(dirname "$(command -v squid)")")/lib/squid/security_file_certgen
    "$maker" -c -s $RUN/proxy/certs -M 4MB > /dev/null
    filter="
# The second door opens TLS, reads along, and closes it again.
http_port 3129 ssl-bump cert=$RUN/proxy/filter.crt key=$RUN/proxy/filter.key generate-host-certificates=on
sslcrtd_program $maker -s $RUN/proxy/certs -M 4MB
sslcrtd_children 1
tls_outgoing_options cafile=$RUN/tls/ca.crt
acl start at_step SslBump1
ssl_bump peek start
ssl_bump bump all"
  fi
  cat > $RUN/proxy/squid.conf <<C
# On a server of your own: /etc/squid/squid.conf
http_port 3128

# Names for groups of requests.
acl office src 192.168.10.0/24
acl web_ports port 80 443
acl games dstdomain .games.example

# Who may do what. The first line that fits decides.
http_access deny !web_ports
http_access deny games
http_access allow office
http_access deny all

# How long to try, before the visitor hears that it did not work.
connect_timeout 5 seconds
dns_timeout 5 seconds
forward_max_tries 1

# time, visitor, what the proxy did/its answer, bytes, request, whom it asked
logformat lab %{%H:%M:%S}tl %>a %Ss/%03>Hs %<st %rm %ru -> %<a
access_log stdio:$RUN/proxy/access.log lab
cache_log $RUN/proxy/cache.log
pid_filename $RUN/proxy/squid.pid
coredump_dir $RUN/proxy
visible_hostname files.harbor.internal
cache_mem 8 MB
shutdown_lifetime 1 seconds
pinger_enable off$filter
C
  chown -R proxy $RUN/proxy
}

# Three equal shops behind web, and two programs on web that share the work
# out to them: nginx on port 8080 and HAProxy on port 8070.
balancer_files() {
  local n
  mkdir -p $RUN/lb/nginx
  for n in a b c; do
    mkdir -p "$RUN/lb/shop-$n"
    say "tea 3.00" > "$RUN/lb/shop-$n/prices"
  done
  cat > $RUN/lb/shop.py <<'C'
# shop.py NAME: one of three equal servers, on port 8000. For every visitor it
# reads the file "prices" in its folder. /health only says that the program is
# alive, and /slow thinks for five seconds before it answers.
import sys
import time
from http.server import BaseHTTPRequestHandler
from socketserver import ThreadingTCPServer

NAME = sys.argv[1]


class Shop(BaseHTTPRequestHandler):
    def do_GET(self):
        code = 200
        if self.path == "/health":
            text = "alive"
        else:
            if self.path.split("?")[0] == "/slow":
                time.sleep(5)
            try:
                with open("prices") as file:
                    text = file.read().strip()
            except OSError as error:
                self.log_message("cannot sell anything: %s", error)
                code, text = 500, "sorry"
        asked_for = self.headers.get("X-Forwarded-For")
        self.send_response(code)
        self.end_headers()
        self.wfile.write(f"{NAME}: {text}. You are {self.client_address[0]}, "
                         f"X-Forwarded-For: {asked_for}\n".encode())


ThreadingTCPServer.allow_reuse_address = True
ThreadingTCPServer.daemon_threads = True
ThreadingTCPServer(("0.0.0.0", 8000), Shop).serve_forever()
C
  cat > $RUN/lb/nginx.conf <<C
user root;
pid $RUN/lb/balancer.pid;
error_log $RUN/lb/error.log;
events { }
http {
  log_format pool '\$remote_addr "\$request" \$status from \$upstream_addr after \$request_time s';
  access_log $RUN/lb/access.log pool;
  client_body_temp_path $RUN/lb/nginx; proxy_temp_path $RUN/lb/nginx; fastcgi_temp_path $RUN/lb/nginx;
  uwsgi_temp_path $RUN/lb/nginx; scgi_temp_path $RUN/lb/nginx;

  upstream shops {
    zone shops 64k;
    server 10.0.0.1:8000;
    server 10.0.0.2:8000;
    server 10.0.0.3:8000;
  }
  server {
    listen 8080;
    proxy_connect_timeout 2s;
    proxy_read_timeout 2s;
    proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
    location / { proxy_pass http://shops; }
  }
}
C
  cat > $RUN/lb/haproxy.cfg <<C
global
  stats socket $RUN/lb/haproxy.sock mode 600 level admin

defaults
  mode http
  log stdout format iso daemon
  option httplog
  timeout connect 1s
  timeout client 10s
  timeout server 10s
  retries 0

frontend door
  bind :8070
  default_backend shops

backend shops
  balance roundrobin
  option forwardfor
  option httpchk GET /health
  default-server check inter 2s fall 3 rise 2
  server shop-a 10.0.0.1:8000
  server shop-b 10.0.0.2:8000
  server shop-c 10.0.0.3:8000

listen numbers
  bind 127.0.0.1:8404
  stats enable
  stats uri /
C
}

dns_files() {
  mkdir -p $RUN/named
  # One program plays four servers, told apart by the address you ask:
  # .53 the resolver, .101 the root, .102 the "example" registry, .103 ours.
  cat > $RUN/named/root.zone <<'Z'
$TTL 86400
.                 IN SOA a.root.example. hostmaster.example. 2026120101 1800 900 604800 86400
.                 IN NS  a.root.example.
a.root.example.   IN A   192.0.2.101
example.          IN NS  a.nic.example.
a.nic.example.    IN A   192.0.2.102
Z
  cat > $RUN/named/example.zone <<'Z'
$TTL 86400
example.          IN SOA a.nic.example. hostmaster.example. 2026120101 1800 900 604800 900
example.          IN NS  a.nic.example.
a.nic.example.    IN A   192.0.2.102
a.root.example.   IN A   192.0.2.101
harbor.example.   IN NS  ns1.harbor.example.
ns1.harbor.example. IN A 192.0.2.103
Z
  cat > $RUN/named/harbor.zone <<'Z'
$TTL 300
@       IN SOA ns1 hostmaster 2026120101 3600 900 604800 60
@       IN NS  ns1
@       IN A   192.0.2.80
@       IN MX  10 mail
@       IN TXT "v=spf1 mx -all"
@       IN CAA 0 issue "ca.example"
ns1     IN A   192.0.2.103
web     IN A   192.0.2.80
web     IN AAAA 2001:db8:80::80
www     IN CNAME web
mail    IN A   192.0.2.80
api     60 IN A 192.0.2.80
_ssh._tcp IN SRV 10 5 22 web
Z
  cat > $RUN/named/reverse.zone <<'Z'
$TTL 3600
@       IN SOA ns1.harbor.example. hostmaster.harbor.example. 2026120101 3600 900 604800 60
@       IN NS  ns1.harbor.example.
1       IN PTR edge.isp2.example.
53      IN PTR resolver.isp2.example.
80      IN PTR web.harbor.example.
Z
  printf '.  3600000 IN NS a.root.example.\na.root.example. 3600000 IN A 192.0.2.101\n' > $RUN/named/hints
  cat > $RUN/named/named.conf <<C
options { directory "$RUN/named"; pid-file "$RUN/named/pid"; session-keyfile "$RUN/named/key";
  listen-on { any; }; listen-on-v6 { any; }; dnssec-validation no; allow-query { any; };
  minimal-responses no-auth-recursive; empty-zones-enable no; query-source address 192.0.2.53; };
controls { };
view root     { match-destinations { 192.0.2.101; }; recursion no; zone "."       { type primary; file "root.zone"; }; };
view registry { match-destinations { 192.0.2.102; }; recursion no; zone "example" { type primary; file "example.zone"; }; };
view harbor   { match-destinations { 192.0.2.103; }; recursion no; zone "harbor.example" { type primary; file "harbor.zone"; allow-transfer { none; }; }; };
view resolver { match-destinations { any; }; recursion yes; allow-recursion { any; };
  zone "." { type hint; file "hints"; };
  zone "2.0.192.in-addr.arpa" { type primary; file "reverse.zone"; }; };
C
}

router_files() {
  cat > $RUN/dnsmasq.conf <<C
no-resolv
no-hosts
server=192.0.2.53
interface=eth0,eth1
bind-interfaces
domain=harbor.internal
local=/harbor.internal/
host-record=files.harbor.internal,192.168.20.5,2001:db8:20::5
host-record=gw.harbor.internal,192.168.10.1
dhcp-range=192.168.10.100,192.168.10.150,255.255.255.0,1h
dhcp-option=option:router,192.168.10.1
dhcp-option=option:dns-server,192.168.10.1
dhcp-range=2001:db8:10::,ra-stateless,64,1h
enable-ra
dhcp-leasefile=$RUN/leases
pid-file=$RUN/dnsmasq.pid
log-facility=$RUN/dnsmasq.log
log-dhcp
C
}

web_files() {
  mkdir -p $RUN/www $RUN/tls $RUN/nginx
  say "<h1>Harbor</h1>" > $RUN/www/index.html
  head -c 20000000 /dev/zero > $RUN/www/big.bin
  if [ ! -f $RUN/tls/site.crt ]; then
    (cd $RUN/tls
     openssl req -x509 -newkey rsa:2048 -nodes -days 3650 -subj "/CN=Harbor Lab CA" -keyout ca.key -out ca.crt
     openssl req -newkey rsa:2048 -nodes -subj "/CN=www.harbor.example" -keyout site.key -out site.csr
     printf 'subjectAltName=DNS:www.harbor.example,DNS:harbor.example,DNS:web.harbor.example\n' > san
     openssl x509 -req -in site.csr -CA ca.crt -CAkey ca.key -CAcreateserial -days 90 -extfile san -out site.crt) >/dev/null 2>&1
  fi
  web_config "listen 80; listen [::]:80; listen 443 ssl; listen [::]:443 ssl;" site.crt
}

# web_config LISTEN CERT: write the web server's configuration.
web_config() {
  cat > $RUN/nginx.conf <<C
user root;
pid $RUN/nginx.pid;
error_log $RUN/nginx/error.log;
events { }
http {
  access_log $RUN/nginx/access.log;
  client_body_temp_path $RUN/nginx; proxy_temp_path $RUN/nginx; fastcgi_temp_path $RUN/nginx;
  uwsgi_temp_path $RUN/nginx; scgi_temp_path $RUN/nginx;
  server {
    $1
    http2 on;
    server_name www.harbor.example harbor.example;
    ssl_certificate $RUN/tls/$2; ssl_certificate_key $RUN/tls/site.key;
    root $RUN/www;
    location = /old { return 301 /; }
    location = /api/health { default_type application/json; return 200 '{"ok":true}\n'; }
  }
}
C
  # nginx before 1.25.1 spells HTTP/2 as part of "listen".
  if ! nginx -t -c $RUN/nginx.conf >/dev/null 2>&1; then
    sed -i -e '/http2 on;/d' -e 's/ssl;/ssl http2;/g' $RUN/nginx.conf
  fi
}

ssh_files() {
  command -v ssh-keygen >/dev/null || return 0
  mkdir -p /run/sshd $RUN/ssh
  [ -f $RUN/ssh/host ] || ssh-keygen -q -t ed25519 -N '' -C files -f $RUN/ssh/host
  [ -f $RUN/ssh/id ] || ssh-keygen -q -t ed25519 -N '' -C laptop -f $RUN/ssh/id
  cp $RUN/ssh/id.pub $RUN/ssh/authorized
  chmod 755 $RUN $RUN/ssh; chmod 600 $RUN/ssh/authorized
  cat > $RUN/ssh/sshd_config <<C
# The settings of the file server's SSH server.
# On a server of your own they are in /etc/ssh/sshd_config.
HostKey $RUN/ssh/host
AuthorizedKeysFile $RUN/ssh/authorized
PidFile $RUN/ssh/pid
PermitRootLogin yes
PasswordAuthentication yes
KbdInteractiveAuthentication no
UsePAM yes
PrintMotd no
Subsystem sftp internal-sftp
C
  # The laptop is the one machine with the key. All machines of the lab share
  # your own home folder, so the lab keeps its key and its list of known
  # servers in its own place, and tells the laptop's ssh where they are.
  mkdir -p /etc/netns/laptop/ssh
  printf 'Host *\n  IdentityFile %s\n  UserKnownHostsFile %s\n' $RUN/ssh/id $RUN/ssh/known_hosts \
    > /etc/netns/laptop/ssh/ssh_config
}

# ---------------------------------------------------------------- faults

FAULTS="mask gateway resolver duplicate-ip firewall service-down localhost-only no-nat return-route mtu loss slow-line stale-arp ipv6-only-broken loop wrong-record expired-cert half-chain dns-drop"

# A new certificate for the web server, in three files as real authorities hand
# them out. This time an intermediate authority has signed it.
new_certificate() {
  (cd $RUN/tls && printf 'basicConstraints=critical,CA:TRUE\nkeyUsage=critical,keyCertSign,cRLSign\n' > middle.ext
   openssl req -newkey rsa:2048 -nodes -subj "/CN=Harbor Lab Intermediate" -keyout middle.key -out middle.csr
   openssl x509 -req -in middle.csr -CA ca.crt -CAkey ca.key -CAcreateserial -days 1000 -extfile middle.ext -out new-chain.pem
   openssl x509 -req -in site.csr -CA new-chain.pem -CAkey middle.key -CAcreateserial -days 90 -extfile san -out new-cert.pem
   cat new-cert.pem new-chain.pem > new-fullchain.pem) >/dev/null 2>&1
}

# `openssl ca` is the one command that can back-date a certificate in every
# version of OpenSSL.
old_certificate() {
  (cd $RUN/tls && : > index.txt && echo 1000 > serial && cat > ca.cnf <<'C'
[ca]
default_ca = lab
[lab]
database = index.txt
unique_subject = no
serial = serial
new_certs_dir = .
default_md = sha256
policy = any
[any]
commonName = supplied
C
   openssl ca -batch -config ca.cnf -cert ca.crt -keyfile ca.key -in site.csr -extfile san \
     -startdate 20260101000000Z -enddate 20260401000000Z -notext -out old.crt) >/dev/null 2>&1
}

# The settings may name another file by now, if a fault was repaired by hand.
use_certificate() { sed -i "s|ssl_certificate [^;]*;|ssl_certificate $RUN/tls/$1;|" $RUN/nginx.conf; service reload nginx; }

fault() {
  case $1 in
    mask)            ip -n laptop -4 address flush dev eth0
                     ip -n laptop address add 192.168.10.20/16 dev eth0
                     ip -n laptop route add default via 192.168.10.1 ;;
    gateway)         ip -n laptop route replace default via 192.168.10.254 ;;
    resolver)        printf 'nameserver 192.168.10.53\n' > /etc/netns/laptop/resolv.conf ;;
    duplicate-ip)    ip -n phone link set eth0 up; ip -n phone address add 192.168.10.30/24 dev eth0
                     ip -n phone route add default via 192.168.10.1 ;;
    firewall)        on gw nft insert rule inet filter forward ip daddr 192.0.2.80 tcp dport 443 drop ;;
    service-down)    service stop nginx ;;
    localhost-only)  service stop nginx
                     web_config "listen 127.0.0.1:80; listen [::1]:80; listen 127.0.0.1:443 ssl; listen [::1]:443 ssl;" site.crt
                     service start nginx >/dev/null 2>&1 ;;
    no-nat)          on gw nft flush table ip nat ;;
    return-route)    ip -n isp2 route del 203.0.113.0/29 ;;
    mtu)             ip -n isp1 link set eth1 mtu 1400; ip -n isp2 link set eth0 mtu 1400
                     on isp1 nft -f - <<'N'
table ip hide { chain out { type filter hook output priority 0; icmp type destination-unreachable icmp code frag-needed drop; }; }
N
                     on isp2 nft -f - <<'N'
table ip hide { chain out { type filter hook output priority 0; icmp type destination-unreachable icmp code frag-needed drop; }; }
N
                     ;;
    loss)            on isp1 tc qdisc replace dev eth1 root netem delay 9ms loss 4% limit 1000
                     on isp2 tc qdisc replace dev eth0 root netem delay 9ms loss 4% limit 1000 ;;
    slow-line)       on isp1 tc qdisc replace dev eth0 root netem delay 2ms rate 4mbit limit 400 ;;
    stale-arp)       ip -n laptop neighbour replace 192.168.10.1 lladdr 02:00:00:00:10:99 dev eth0 nud permanent ;;
    ipv6-only-broken) ip -n isp1 -6 route replace blackhole 2001:db8:80::/64 ;;
    loop)            ip -n isp2 route replace 192.0.2.80/32 via 198.51.100.1 ;;
    wrong-record)    sed -i 's/^web     IN A .*/web     IN A   192.0.2.88/' $RUN/named/harbor.zone
                     service restart named    # the provider's resolver forgets what it had cached,
                     kill -HUP "$(cat $RUN/dnsmasq.pid)" ;;   # and so does the office's router
    expired-cert)    old_certificate || die "openssl could not make the expired certificate"
                     use_certificate old.crt ;;
    half-chain)      new_certificate || die "openssl could not make the new certificate"
                     use_certificate new-cert.pem ;;
    dns-drop)        kill -HUP "$(cat $RUN/dnsmasq.pid)"      # forget what the office had cached
                     on gw nft insert rule inet filter forward udp dport 53 drop
                     on gw nft -f - <<'N'
table inet block { chain out { type filter hook output priority 0; udp dport 53 oifname "eth2" drop; }; }
N
                     ;;
    *)               die "no fault called '$1'. Try: $FAULTS" ;;
  esac
  printf '%s\n' "$1" > $RUN/fault
}

explain() {
  case $1 in
    mask)            say "The laptop's prefix is /16 instead of /24, so it thinks the file server is a neighbour and never uses the router." ;;
    gateway)         say "The laptop's default gateway is 192.168.10.254, where nothing lives." ;;
    resolver)        say "The laptop asks 192.168.10.53 for names, and nothing answers there." ;;
    duplicate-ip)    say "The phone has taken 192.168.10.30, which is the desk's address." ;;
    firewall)        say "The office router silently drops traffic to the web server's port 443." ;;
    service-down)    say "The web server program is not running." ;;
    localhost-only)  say "The web server listens on 127.0.0.1 only, so nobody outside the machine can reach it." ;;
    no-nat)          say "The office router stopped translating addresses, so replies have nowhere to go." ;;
    return-route)    say "The second provider lost its route back to the office's public block." ;;
    mtu)             say "The providers' link carries only 1400-byte packets and the ICMP message that says so is filtered." ;;
    loss)            say "The providers' link loses 4% of packets in each direction." ;;
    slow-line)       say "The access line is down to 4 Mbit/s with a deep queue in front of it." ;;
    stale-arp)       say "The laptop has a permanent, wrong hardware address for its router." ;;
    ipv6-only-broken) say "The first provider throws away IPv6 traffic to the data centre. IPv4 is fine." ;;
    loop)            say "The second provider sends the web server's traffic back to the first: a routing loop." ;;
    wrong-record)    say "The name web.harbor.example points at 192.0.2.88, where nothing lives." ;;
    expired-cert)    say "The web server is using a certificate that has expired." ;;
    half-chain)      say "The web server sends its new certificate without the intermediate one that links it to the authority." ;;
    dns-drop)        say "The office router drops DNS traffic going out to the internet." ;;
  esac
}

# ---------------------------------------------------------------- extras

# Small networks beside the office, for what the office does not have. Each
# is built by: extra NAME. They vanish with down and fix.
EXTRAS="loop vlans bond wifi ospf bgp quic ftp share mail watch balancer tunnel pair proxy cloud firms"

# host NAME SWITCH ADDRESS MAC: a new machine with one cable to a switch.
host() {
  machine "$1"
  plug "$1" eth0 "$4" "$2"
  ip -n "$1" link set eth0 up
  ip -n "$1" address add "$3" dev eth0
}

# FRR is the routing program of the extra networks ospf and bgp. Every router
# runs its own copy, with its files in $RUN/frr/NAME. "run r1 vtysh" finds the
# copy of r1, because run and shell put $RUN/bin at the front of the path.
FRR=/usr/lib/frr

# routers EXTRA DAEMON NAME...: new machines that pass packets on, each with
# a folder for its routing program.
routers() {
  local name=$1 d=$2 h real
  shift 2
  real=$(command -v vtysh) && [ -x $FRR/zebra ] && [ -x "$FRR/$d" ] ||
    die "the extra network '$name' needs: apt install frr"
  mkdir -p $RUN/bin
  printf '%s\n' '#!/bin/sh' \
    "# The lab's vtysh talks to the routing program of the machine it runs on." \
    "d=$RUN/frr/\$(ip netns identify \$\$)" \
    "exec $real --vty_socket \"\$d\" --config_dir \"\$d\" \"\$@\"" > $RUN/bin/vtysh
  chmod +x $RUN/bin/vtysh
  machine "$@"
  for h in "$@"; do
    on "$h" sysctl -qw net.ipv4.ip_forward=1
    mkdir -p "$RUN/frr/$h"
    printf 'hostname %s\nlog file %s/zebra.log\n' "$h" "$RUN/frr/$h" > "$RUN/frr/$h/zebra.conf"
    printf 'hostname %s\nlog file %s/%s.log\n' "$h" "$RUN/frr/$h" "$d" > "$RUN/frr/$h/$d.conf"
    # "write memory" then saves into this folder, and not into /etc/frr.
    printf 'service integrated-vtysh-config\n' > "$RUN/frr/$h/vtysh.conf"
    # FRR gives up root's rights when it starts, and runs as the user frr.
    chown frr:frr "$RUN/frr/$h"
  done
}

# route_with DAEMON NAME...: start the routing program on these machines.
route_with() {
  local d=$1 h p dir
  shift
  for h in "$@"; do
    dir=$RUN/frr/$h
    for p in zebra "$d"; do
      # bgpd can compare what it hears with the signed list, if its part for
      # that is installed.
      set --
      [ "$p" != bgpd ] || ! signed_list_possible || set -- -M rpki
      unconfined "$h" "$FRR/$p" -d -f "$dir/$p.conf" -i "$dir/$p.pid" \
        -z "$dir/zserv.api" --vty_socket "$dir" "$@" > "$dir/$p.start" 2>&1 ||
        die "$p did not start on $h: $(cat "$dir/$p.start")"
    done
  done
}

# The signed list of who may announce which block (RPKI) needs two more
# packages. Without them the extra network bgp works, and has no such list.
signed_list_possible() {
  command -v stayrtr > /dev/null && ls /usr/lib/*/frr/modules/bgpd_rpki.so > /dev/null 2>&1
}

# signed_list NAME...: on each of these machines, a small server hands the
# signed list to the routing program, at 127.0.0.1 port 3323. In real life a
# program collects the signatures from all over the world. Here they are in a
# file.
signed_list() {
  local h
  cat > $RUN/frr/signed.json <<'J'
{
  "roas": [
    { "asn": 65001, "prefix": "203.0.113.0/24", "maxLength": 24, "ta": "lab" },
    { "asn": 65030, "prefix": "192.0.2.0/24",   "maxLength": 24, "ta": "lab" }
  ]
}
J
  for h in "$@"; do
    on "$h" setsid setpriv --reuid=65534 --regid=65534 --clear-groups stayrtr -bind 127.0.0.1:3323 \
      -cache $RUN/frr/signed.json -checktime=false -refresh 5 -metrics.addr 127.0.0.1:9847 \
      > "$RUN/frr/$h/signed-list.log" 2>&1 &
  done
}

# ospf_cable A B COST: a cable between rA and rB, in the network 10.1.AB.0/24.
ospf_cable() {
  local a=$1 b=$2 h o
  cable "r$a" "to-r$b" - "r$b" "to-r$a" -
  for h in $a $b; do
    o=$((a + b - h))
    ip -n "r$h" link set "to-r$o" up
    ip -n "r$h" address add "10.1.$a$b.$h/24" dev "to-r$o"
    printf 'interface to-r%s\n ip ospf network point-to-point\n ip ospf cost %s\n ip ospf hello-interval 1\n ip ospf dead-interval 4\n' \
      "$o" "$3" >> "$RUN/frr/r$h/ospfd.conf"
  done
}

# as_of NAME: the number of an organisation of the extra network bgp.
as_of() {
  case $1 in office) echo 65001 ;; north) echo 65010 ;; south) echo 65020 ;; harbor) echo 65030 ;; esac
}

# bgp_cable A B NET KIND: a cable between two organisations. A gets NET.1 and
# B gets NET.2. KIND says what B is for A: its customer, or its peer.
bgp_cable() {
  local a=$1 b=$2 net=$3 kind=$4
  cable "$a" "to-$b" - "$b" "to-$a" -
  ip -n "$a" link set "to-$b" up
  ip -n "$a" address add "$net.1/24" dev "to-$b"
  ip -n "$b" link set "to-$a" up
  ip -n "$b" address add "$net.2/24" dev "to-$a"
  printf ' neighbor %s remote-as %s\n neighbor %s timers connect 2\n' \
    "$net.2" "$(as_of "$b")" "$net.2" >> "$RUN/frr/$a/bgpd.conf"
  printf ' neighbor %s remote-as %s\n neighbor %s timers connect 2\n' \
    "$net.1" "$(as_of "$a")" "$net.1" >> "$RUN/frr/$b/bgpd.conf"
  [ "$kind" = customer ] || return 0
  # The provider prefers what it hears from a customer. The customer tells
  # its provider about its own block, and about nothing else.
  printf ' neighbor %s route-map CUSTOMER in\n' "$net.2" >> "$RUN/frr/$a/bgpd.conf"
  printf ' neighbor %s prefix-list OWN out\n' "$net.1" >> "$RUN/frr/$b/bgpd.conf"
}

# The extra "quic": a small HTTP/3 server and a client for it, written with the
# Python library aioquic, because curl and nginx of Ubuntu speak no HTTP/3.
quic_files() {
  mkdir -p $RUN/bin
  cat > $RUN/quic-server.py <<'PY'
"""The lab's HTTP/3 server. HTTP/3 is HTTP over QUIC, on UDP port 443.

/clock sends a number every second. Every other path is a file, sent in pieces
of 500 bytes, one piece every 100 ms. For comparison, port 9100 has the same
clock over TCP, and port 9101 the four pictures, mixed on one TCP connection.
"""
import asyncio
import logging
from pathlib import Path

from aioquic.asyncio import QuicConnectionProtocol, serve
from aioquic.h3.connection import H3_ALPN, H3Connection
from aioquic.h3.events import HeadersReceived
from aioquic.quic.configuration import QuicConfiguration
from aioquic.quic.events import ProtocolNegotiated

RUN = Path("/run/netlab")
PICTURES = [RUN / f"www/pic{n}.jpg" for n in (1, 2, 3, 4)]


class Web(QuicConnectionProtocol):
    count, client, checked, http = 0, None, True, None

    def say(self, *words):
        print(f"connection {self.number}:", *words, flush=True)

    def datagram_received(self, data, addr):
        super().datagram_received(data, addr)
        if self.client is None:
            Web.count += 1
            self.number = Web.count
            self.say("opened by", *addr[:2])
        elif self.client != addr:
            self.say("same client, new address:", *addr[:2])
            self.checked = False
        self.client = addr
        if not self.checked and self._quic._network_paths[0].is_validated:
            self.checked = True
            self.say("sent a random number there, and it came back")

    def quic_event_received(self, event):
        if isinstance(event, ProtocolNegotiated):
            self.http = H3Connection(self._quic)
        for e in self.http.handle_event(event) if self.http else ():
            if isinstance(e, HeadersReceived):
                path = dict(e.headers)[b":path"].decode()
                self.say("stream", e.stream_id, "asks for", path)
                asyncio.ensure_future(self.answer(e.stream_id, path))

    async def answer(self, stream, path):
        file = RUN / "www" / path.lstrip("/")
        clock = path == "/clock"
        found = clock or file.is_file()
        self.http.send_headers(stream, [(b":status", b"200" if found else b"404")], not found)
        data = b"" if clock or not found else file.read_bytes()
        for i in range(1, 1000) if clock else range(0, len(data), 500):
            piece = b"%d" % i if clock else data[i:i + 500]
            self.http.send_data(stream, piece, not clock and i + 500 >= len(data))
            self.transmit()
            await asyncio.sleep(1 if clock else 0.1)


async def clock(_, writer):
    for n in range(1, 1000):
        writer.write(b"%d\n" % n)
        await asyncio.sleep(1)


async def mixed(_, writer):
    files = [p.read_bytes() for p in PICTURES]
    for i in range(0, len(files[0]), 500):
        for n, file in enumerate(files):
            writer.write(bytes([n]) + file[i:i + 500])
        await asyncio.sleep(0.1)
    writer.close()


async def main():
    conf = QuicConfiguration(is_client=False, alpn_protocols=H3_ALPN)
    conf.load_cert_chain(RUN / "tls/site.crt", RUN / "tls/site.key")
    await serve("0.0.0.0", 443, configuration=conf, create_protocol=Web)
    await asyncio.start_server(clock, "0.0.0.0", 9100)
    await asyncio.start_server(mixed, "0.0.0.0", 9101)
    await asyncio.Event().wait()

logging.disable()
asyncio.run(main())
PY
  cat > $RUN/bin/h3get <<'PY'
#!/usr/bin/env python3
"""The lab's HTTP/3 client.

h3get PATH...         ask for all of them at once, on one connection
h3get --fresh PATH    the same. If this computer gets another address, go on
                      with a fresh connection ID, as a phone does
h3get --tcp           the four pictures, mixed on one TCP connection
"""
import asyncio
import os
import socket
import sys
import time

from aioquic.asyncio import QuicConnectionProtocol, connect
from aioquic.h3.connection import H3_ALPN, H3Connection
from aioquic.h3.events import DataReceived, HeadersReceived
from aioquic.quic.configuration import QuicConfiguration

NAME, SERVER = "www.harbor.example", "192.0.2.80"


class Answer:
    """What has come of one file, and the longest pause between two pieces."""

    def __init__(self, path):
        self.path, self.size, self.last, self.pause = path, 0, None, 0
        self.done = asyncio.get_running_loop().create_future()

    def piece(self, data, end):
        now = time.monotonic()
        if self.path == "/clock" and data:
            print("tick", data.decode(), flush=True)
        self.pause = max(self.pause, now - (self.last or now))
        self.last, self.size = now, self.size + len(data)
        if end and not self.done.done():
            pause = f", longest pause {self.pause * 1000:.0f} ms" if self.pause else ""
            print(f"{self.path}: {self.size} bytes{pause}", flush=True)
            self.done.set_result(None)


class Client(QuicConnectionProtocol):
    http = None

    def ask(self, path):
        stream = self._quic.get_next_available_stream_id()
        self.asked[stream] = Answer(path)
        self.http.send_headers(stream, [
            (b":method", b"GET"), (b":scheme", b"https"),
            (b":authority", NAME.encode()), (b":path", path.encode())], True)
        self.transmit()
        return self.asked[stream].done

    def quic_event_received(self, event):
        for e in self.http.handle_event(event) if self.http else ():
            if isinstance(e, HeadersReceived) and dict(e.headers)[b":status"] != b"200":
                print(self.asked[e.stream_id].path, "does not exist")
            data = e.data if isinstance(e, DataReceived) else b""
            if data or e.stream_ended:
                self.asked[e.stream_id].piece(data, e.stream_ended)

    async def stay_alive(self, fresh):
        """A sign of life every second, because NAT tables forget UDP quickly."""
        mine = my_address()
        while True:
            await asyncio.sleep(1)
            now = my_address()
            if fresh and now not in (mine, None):
                print(f"my address is {now} now, so I take a fresh connection ID", flush=True)
                self.change_connection_id()
                mine = now
            self._quic.send_ping(0)
            self.transmit()


def my_address():
    """The address that this computer would send from. Nothing is sent."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        try:
            s.connect((SERVER, 443))
            return s.getsockname()[0]
        except OSError:
            return None


async def over_quic(paths, fresh):
    conf = QuicConfiguration(alpn_protocols=H3_ALPN, server_name=NAME, idle_timeout=10)
    conf.load_verify_locations("/run/netlab/tls/ca.crt")
    if "SSLKEYLOGFILE" in os.environ:       # the same variable as in curl and in browsers
        conf.secrets_log_file = open(os.environ["SSLKEYLOGFILE"], "a", buffering=1)
    async with connect(SERVER, 443, configuration=conf, create_protocol=Client) as c:
        c.http, c.asked = H3Connection(c._quic), {}
        alive = asyncio.ensure_future(c.stay_alive(fresh))
        await asyncio.gather(*[c.ask(p) for p in paths])
        alive.cancel()


async def over_tcp():
    reader, writer = await asyncio.open_connection(SERVER, 9101)
    answers = [Answer(f"/pic{n}.jpg") for n in (1, 2, 3, 4)]
    for _ in range(160):
        a = answers[(await reader.readexactly(1))[0]]
        a.piece(await reader.readexactly(500), a.size == 19500)
    writer.close()


words = sys.argv[1:]
paths = [w for w in words if not w.startswith("--")]
try:
    asyncio.run(over_tcp() if "--tcp" in words else over_quic(paths, "--fresh" in words))
except ConnectionError:
    sys.exit("h3get: no answer from " + SERVER + " on UDP port 443")
except KeyboardInterrupt:
    pass
PY
  chmod +x $RUN/bin/h3get
}

# radios MACHINE...: give each of them a simulated radio, called wlan0.
radios() {
  local n v s old=
  [ ! -d /sys/module/mac80211_hwsim ] || die "this machine uses simulated radios already"
  for n in /sys/class/ieee80211/*; do old="$old ${n##*/}"; done
  modprobe mac80211_hwsim radios=$# 2>/dev/null ||
    die "this kernel has no simulated radios. On Ubuntu: apt install linux-modules-extra-$(uname -r)"
  touch $RUN/radios
  udevadm settle 2>/dev/null || true
  for n in /sys/class/ieee80211/*; do
    n=${n##*/}
    case "$old " in *" $n "*) continue ;; esac      # a real radio of this machine
    s=$1; shift
    iw phy "$n" set netns name "$s" 2>/dev/null ||
      die "the simulated radio $n does not let itself be moved into '$s'. 'fix' removes what is left"
    v=$(on "$s" iw dev | awk '$1 == "Interface" { print $2; exit }')
    [ "$v" = wlan0 ] || ip -n "$s" link set "$v" name wlan0
  done
}

extra() {
  local name=$1 s n v
  grep -qsx "$name" $RUN/extras && die "the extra network '$name' is there already"
  if one_of "$name" "$GUARD_EXTRAS"; then guard_extra "$name"; printf '%s\n' "$name" >> $RUN/extras; return; fi
  case $name in
    signed|login|sensor|crowd|zones|incident|twin|box|guestrouter|manyhosts|sameaddress|secondrouter|oldtls|logins|safelogs|signedtime|wayout|oldrules|lostkey|badge|thirdrouter|suspicion)
      die "'$name' is in a second file. Put it beside this one: curl -O https://rapidclock.github.io/assets/labs/netguard.sh" ;;
    loop)
      # Two switches with two cables between them, and spanning tree on.
      # swb has the smaller address and wins the election. Each cable takes
      # a millisecond, so that a storm is something to watch and not to fear:
      # a frame that goes round in circles passes 500 times a second, not a
      # million times.
      switch swa swb
      ip -n swa link set br0 address 02:00:00:00:aa:00
      ip -n swb link set br0 address 02:00:00:00:0b:00
      for s in link1 link2; do
        cable swa $s - swb $s -
        ip -n swa link set $s master br0 up
        ip -n swb link set $s master br0 up
        on swa tc qdisc add dev $s root netem delay 1ms 2>/dev/null || true
        on swb tc qdisc add dev $s root netem delay 1ms 2>/dev/null || true
      done
      # Real switches wait 15 seconds twice before a port may forward. Here: 2.
      for s in swa swb; do ip -n $s link set br0 type bridge stp_state 1 forward_delay 200; done
      host pca swa 10.77.0.1/24 02:00:00:00:77:01
      host pcb swb 10.77.0.2/24 02:00:00:00:77:02
      say "Two switches, swa and swb, with two cables between them (link1, link2)."
      say "pca (10.77.0.1) hangs on swa, pcb (10.77.0.2) on swb. Try: run swa bridge link" ;;
    vlans)
      # One switch that is cut into two networks, and a router on a trunk.
      # pc1 and pc3 are staff (VLAN 10), pc2 is a guest (VLAN 20).
      machine swv pc1 pc2 pc3 rtr
      for n in 1 2 3; do : > /etc/netns/pc$n/resolv.conf; done   # a DHCP client writes here
      ip -n swv link add br0 type bridge vlan_filtering 1 stp_state 0 mcast_snooping 0
      ip -n swv link set br0 up
      on swv bridge vlan del dev br0 vid 1 self
      n=1
      for v in 10 20 10; do
        cable pc$n eth0 02:00:00:00:00:1$n swv port$n -
        ip -n swv link set port$n master br0 up
        # A new port is in VLAN 1. Take it out, and make it an access port.
        on swv bridge vlan del dev port$n vid 1
        on swv bridge vlan add dev port$n vid $v pvid untagged
        ip -n pc$n link set eth0 up
        ip -n pc$n address add 10.0.$v.1$n/24 dev eth0
        ip -n pc$n route add default via 10.0.$v.1
        n=$((n + 1))
      done
      # The trunk: both numbers, and no frame travels without a tag.
      cable rtr eth0 02:00:00:00:00:01 swv port4 -
      ip -n swv link set port4 master br0 up
      on swv bridge vlan del dev port4 vid 1
      ip -n rtr link set eth0 up
      for v in 10 20; do
        on swv bridge vlan add dev port4 vid $v
        ip -n rtr link add link eth0 name eth0.$v type vlan id $v
        ip -n rtr address add 10.0.$v.1/24 dev eth0.$v
        ip -n rtr link set eth0.$v up
      done
      on rtr sysctl -qw net.ipv4.ip_forward=1
      say "A switch swv with pc1 (10.0.10.11) and pc3 (10.0.10.13) in VLAN 10, pc2 (10.0.20.12)"
      say "in VLAN 20, and the router rtr on a trunk. Try: run swv bridge vlan show" ;;
    firms)
      # Two companies that have chosen the same addresses, 10.0.0.0/16, and
      # a line between their routers. Each has a file server at 10.0.0.10.
      machine files-a gw-a gw-b
      switch swb-b
      cable files-a eth0 - gw-a lan -
      cable gw-a line - gw-b line -
      cable gw-b lan - swb-b gw-b -
      ip -n swb-b link set gw-b master br0 up
      host desk-b  swb-b 10.0.0.77/16 02:00:00:00:b0:77
      host files-b swb-b 10.0.0.10/16 02:00:00:00:b0:10
      ip -n files-a link set eth0 up
      ip -n files-a address add 10.0.0.10/16 dev eth0
      for s in a b; do
        ip -n gw-$s link set lan up
        ip -n gw-$s address add 10.0.0.1/16 dev lan
        ip -n gw-$s link set line up
        on gw-$s sysctl -qw net.ipv4.ip_forward=1
        mkdir -p $RUN/firms/$s
      done
      ip -n gw-a address add 172.31.0.1/30 dev line
      ip -n gw-b address add 172.31.0.2/30 dev line
      for h in files-a files-b desk-b; do ip -n $h route add default via 10.0.0.1; done
      echo "price list of firm A" > $RUN/firms/a/index.html
      echo "price list of firm B" > $RUN/firms/b/index.html
      for s in a b; do
        on files-$s python3 -m http.server 80 -d $RUN/firms/$s > /dev/null 2>&1 &
      done
      say "Firm A: files-a (10.0.0.10) behind gw-a (10.0.0.1)."
      say "Firm B: desk-b (10.0.0.77) and files-b (10.0.0.10) behind gw-b (10.0.0.1)."
      say "A line joins the two routers: 172.31.0.1 is gw-a, 172.31.0.2 is gw-b."
      say "Try: run desk-b curl http://10.0.0.10/" ;;
    bond)
      # Two machines, two cables between them, and both ends treat the two
      # as one (LACP).
      machine b1 b2
      cable b1 eth0 02:00:00:00:30:11 b2 eth0 02:00:00:00:30:21
      cable b1 eth1 02:00:00:00:30:12 b2 eth1 02:00:00:00:30:22
      n=1
      for s in b1 b2; do
        ip -n $s link add bond0 type bond mode 802.3ad lacp_rate fast xmit_hash_policy layer3+4 miimon 100
        ip -n $s link set eth0 master bond0
        ip -n $s link set eth1 master bond0
        ip -n $s link set bond0 up
        ip -n $s address add 10.0.40.$n/24 dev bond0
        n=$((n + 1))
      done
      say "b1 (10.0.40.1) and b2 (10.0.40.2), joined by two cables that act as one."
      say "Try: run b1 cat /proc/net/bonding/bond0" ;;
    wifi)
      # An access point and a laptop, with radios that the kernel simulates.
      # The real Wi-Fi code runs on top of them: the same scan, the same log
      # and the same four messages that prove the password.
      for s in iw hostapd wpa_supplicant; do
        command -v $s > /dev/null || die "the extra network 'wifi' needs: apt install iw hostapd wpasupplicant"
      done
      machine ap sta
      radios ap sta
      mkdir -p $RUN/wifi
      cat > $RUN/wifi/hostapd.conf <<'C'
interface=wlan0
ssid=Harbor
hw_mode=g
channel=6
wpa=2
wpa_key_mgmt=WPA-PSK
rsn_pairwise=CCMP
wpa_passphrase=nine fine ships
C
      ip -n ap address add 10.0.50.1/24 dev wlan0
      on ap hostapd -B -f $RUN/wifi/hostapd.log $RUN/wifi/hostapd.conf > /dev/null ||
        die "the access point did not start: see $RUN/wifi/hostapd.log"
      ip -n sta link set wlan0 up
      say "An access point ap (10.0.50.1) with the network Harbor, and a laptop sta whose"
      say "radio has not joined yet. The password is: nine fine ships"
      say "Try: run sta iw dev wlan0 scan" ;;
    ospf)
      # Four routers in a ring, a network with one machine behind r1 and one
      # behind r4, and FRR's OSPF on every router. The costs make r1-r2-r4
      # the cheap way (20) and r1-r3-r4 the dear one (25). A hello goes out
      # every second and a silent neighbour is dead after four, because in a
      # lab nobody wants to wait the usual 40.
      routers ospf ospfd r1 r2 r3 r4
      ospf_cable 1 2 10
      ospf_cable 2 4 10
      ospf_cable 1 3 5
      ospf_cable 3 4 20
      for n in 1 4; do
        machine h$n
        cable h$n eth0 - r$n lan -
        ip -n h$n link set eth0 up
        ip -n h$n address add 10.10.$n.10/24 dev eth0
        ip -n h$n route add default via 10.10.$n.1
        ip -n r$n link set lan up
        ip -n r$n address add 10.10.$n.1/24 dev lan
        printf 'interface lan\n ip ospf cost 10\n ip ospf passive\n' >> $RUN/frr/r$n/ospfd.conf
      done
      for n in 1 2 3 4; do
        printf 'router ospf\n ospf router-id %s.%s.%s.%s\n log-adjacency-changes\n network 10.0.0.0/8 area 0\n' \
          $n $n $n $n >> $RUN/frr/r$n/ospfd.conf
      done
      route_with ospfd r1 r2 r3 r4
      say "Four routers in a ring: r1-r2 and r2-r4 cost 10 each, r1-r3 costs 5, r3-r4 costs 20."
      say "h1 (10.10.1.10) is behind r1, and h4 (10.10.4.10) behind r4."
      say "Try: run r1 vtysh -c 'show ip ospf neighbor'" ;;
    bgp)
      # Four organisations. office (AS 65001) and harbor (AS 65030) each buy
      # from two providers, north (65010) and south (65020), and the two
      # providers exchange traffic for free. clerk is a PC in the office, and
      # shop is harbor's web server.
      routers bgp bgpd office north south harbor
      # Sessions that notice a dead neighbour after three seconds, and that
      # need no policy before they pass anything on. The router ID is the
      # last tie-breaker, so that the result is the same on every start.
      for s in "office 10.0.1.2" "north 10.0.1.1" "south 10.0.2.1" "harbor 10.0.3.2"; do
        printf 'router bgp %s\n bgp router-id %s\n no bgp ebgp-requires-policy\n no bgp network import-check\n bgp bestpath compare-routerid\n bgp log-neighbor-changes\n timers bgp 1 3\n' \
          "$(as_of "${s% *}")" "${s#* }" >> "$RUN/frr/${s% *}/bgpd.conf"
      done
      printf ' network 203.0.113.0/24\n' >> $RUN/frr/office/bgpd.conf
      printf ' network 192.0.2.0/24\n' >> $RUN/frr/harbor/bgpd.conf
      bgp_cable north office 10.0.1 customer
      bgp_cable south office 10.0.2 customer
      bgp_cable north harbor 10.0.3 customer
      bgp_cable south harbor 10.0.4 customer
      bgp_cable north south 10.0.5 peer
      for s in north south; do
        printf '!\nroute-map CUSTOMER permit 10\n set local-preference 200\n' >> $RUN/frr/$s/bgpd.conf
      done
      printf '!\nip prefix-list OWN seq 5 permit 203.0.113.0/24\n' >> $RUN/frr/office/bgpd.conf
      printf '!\nip prefix-list OWN seq 5 permit 192.0.2.0/24\n' >> $RUN/frr/harbor/bgpd.conf
      machine clerk shop
      cable clerk eth0 - office lan -
      cable shop eth0 - harbor lan -
      ip -n clerk link set eth0 up
      ip -n clerk address add 203.0.113.10/24 dev eth0
      ip -n clerk route add default via 203.0.113.1
      ip -n office link set lan up
      ip -n office address add 203.0.113.1/24 dev lan
      ip -n shop link set eth0 up
      ip -n shop address add 192.0.2.80/24 dev eth0
      ip -n shop address add 192.0.2.200/24 dev eth0
      ip -n shop route add default via 192.0.2.1
      ip -n harbor link set lan up
      ip -n harbor address add 192.0.2.1/24 dev lan
      route_with bgpd office north south harbor
      if signed_list_possible; then signed_list office north harbor
      else say "(Without the signed list. It needs: apt install frr-rpki-rtrlib stayrtr)"; fi
      say "Four organisations: office (AS 65001, 203.0.113.0/24) and harbor (AS 65030, 192.0.2.0/24)"
      say "each buy from north (AS 65010) and south (AS 65020). clerk (203.0.113.10) is a PC in"
      say "the office. shop is harbor's server, with the addresses 192.0.2.80 and 192.0.2.200."
      say "Try: run office vtysh -c 'show ip bgp summary'" ;;
    quic)
      # No network, but one more server on web, beside nginx.
      python3 -c 'import aioquic' 2> /dev/null || die "the extra 'quic' needs: apt install python3-aioquic"
      for n in 1 2 3 4; do head -c 20000 /dev/urandom > $RUN/www/pic$n.jpg; done
      quic_files
      on web setsid python3 $RUN/quic-server.py > $RUN/quic.log 2>&1 &
      for n in $(seq 50); do
        [ -z "$(on web ss -Huln sport = :443)" ] || break
        sleep 0.2
      done
      say "web speaks HTTP/3 now, on UDP port 443. Its log is $RUN/quic.log"
      say "Try: run laptop h3get /index.html" ;;
    ftp)
      # No network either: an FTP server on web, out in the data centre.
      command -v vsftpd > /dev/null || die "the extra 'ftp' needs: apt install vsftpd"
      ftp_files
      service start vsftpd
      say "web is an FTP server now, too. Its settings are in $RUN/ftp/vsftpd.conf, its log is $RUN/ftp/log"
      say "Try: run laptop curl ftp://192.0.2.80/" ;;
    share)
      # Shared folders on files: one over NFS, two over SMB.
      for s in smbd smbclient exportfs mount.nfs4; do
        command -v $s > /dev/null || die "the extra 'share' needs: apt install samba smbclient nfs-kernel-server"
      done
      modprobe nfsd 2> /dev/null || true
      grep -q nfsd /proc/filesystems || die "this kernel has no NFS server. On Ubuntu: apt install linux-modules-extra-$(uname -r)"
      share_files
      printf 'sunny day\nsunny day\n' | on files smbpasswd -c $RUN/share/smb.conf -a -s ann > /dev/null
      service start smbd
      service start nfs
      say "files shares three folders now: plans over NFS (for the laptop), and public and books"
      say "over SMB. Ann's password is: sunny day"
      say "Try: run laptop smbclient -N -L //192.168.20.5" ;;
    mail)
      # Two mail servers. The office's takes Bob's mail and sends it on, and
      # harbor's has Ann's mailbox.
      command -v postfix > /dev/null || die "the extra 'mail' needs: apt install postfix"
      mail_files
      service start mail-office
      service start mail-harbor
      say "files is mail.office.example now, where Bob has his mailbox. web is mail.harbor.example,"
      say "where Ann has hers. The boxes are in $RUN/mail/boxes, the logs are $RUN/mail/files/log"
      say "and $RUN/mail/web/log. Try: run laptop nc 192.0.2.80 25" ;;
    watch)
      # What watches a network: the router answers questions (SNMP) and
      # writes down every conversation; files collects both, and log lines.
      for s in snmpd snmpget rsyslogd chronyd softflowd nfcapd nfdump; do
        command -v $s > /dev/null || die "the extra 'watch' needs: apt install snmpd snmp rsyslog chrony softflowd nfdump"
      done
      watch_files
      service start snmpd
      service start rsyslogd
      service start chronyd
      unconfined dns chronyd -x -u root -f $RUN/watch/chrony-dns.conf
      on web setsid python3 $RUN/watch/liar.py < /dev/null > $RUN/watch/liar.log 2>&1 &
      unconfined laptop chronyd -x -u root -f $RUN/watch/chrony-laptop.conf
      on files nfcapd -D -w $RUN/watch/flows -t 10 -p 2055 > $RUN/watch/nfcapd.log 2>&1
      # One reporter for each inside line, because outside, behind the address
      # translation, everybody has the same address.
      for s in eth0 eth1; do
        on gw setsid softflowd -d -i $s -n 192.168.20.5:2055 -v 9 -t maxlife=10 \
          -t expint=2 -t tcp.fin=2 -t udp=5 -t icmp=5 \
          -p $RUN/watch/softflowd-$s.pid -c $RUN/watch/softflowd-$s.ctl \
          "not (src net 192.168.0.0/16 and dst net 192.168.0.0/16) and
           not (src net 2001:db8::/42 and dst net 2001:db8::/42) and not ip6 multicast" \
          < /dev/null > $RUN/watch/softflowd-$s.log 2>&1 &
      done
      say "gw answers questions over SNMP (the password is: harbor) and reports every conversation"
      say "with the internet. files collects those reports, and log lines on UDP port 514."
      say "files, dns and web are time servers. Try: run laptop snmpget -v2c -c harbor 192.168.10.1 1.3.6.1.2.1.1.5.0" ;;
    balancer)
      # Three shops in a network of their own, behind web's second card.
      balancer_files
      switch rack
      plug web eth1 02:00:00:00:00:fe rack
      ip -n web link set eth1 up
      ip -n web address add 10.0.0.254/24 dev eth1
      n=0
      for s in shop-a shop-b shop-c; do
        n=$((n + 1))
        host $s rack 10.0.0.$n/24 02:00:00:00:00:0$n
        ip -n $s route add default via 10.0.0.254
        service start $s
      done
      service start balancer
      if command -v haproxy > /dev/null; then service start haproxy
      else say "(Without HAProxy, for the second half. It needs: apt install haproxy)"; fi
      say "Three equal servers stand behind web: shop-a, shop-b and shop-c (10.0.0.1 to 10.0.0.3,"
      say "port 8000). web shares the work out, with nginx on port 8080 and HAProxy on port 8070."
      say "The settings are $RUN/lb/nginx.conf and $RUN/lb/haproxy.cfg"
      say "Try: run laptop curl http://192.0.2.80:8080/" ;;
    tunnel)
      # The company's inner network, behind web: a database, and the router
      # that all inner machines use. Nobody outside has a route to it.
      command -v wg-quick > /dev/null || die "the extra 'tunnel' needs: apt install wireguard-tools"
      tunnel_files
      switch inner
      plug web eth2 02:00:00:00:14:fe inner
      ip -n web link set eth2 up
      ip -n web address add 10.20.0.254/16 dev eth2
      host core inner 10.20.0.253/16 02:00:00:00:14:fd
      on core sysctl -qw net.ipv4.ip_forward=1
      host db inner 10.20.0.1/16 02:00:00:00:14:01
      ip -n db route add default via 10.20.0.253
      on db nginx -c $RUN/tunnel/nginx.conf
      say "Behind web lies the company's inner network 10.20.0.0/16 now, with the machine db (10.20.0.1),"
      say "a web server, and the router core (10.20.0.253). Nobody on the internet can reach them."
      say "There is no tunnel yet. Build one by hand, or let the lab do it: start tunnel" ;;
    pair)
      # pc -- swin -- router1 and router2 -- swout -- server
      command -v keepalived > /dev/null || die "the extra 'pair' needs: apt install keepalived"
      pair_files
      switch swin swout
      host pc swin 172.16.1.20/24 02:00:00:00:21:20
      ip -n pc route add default via 172.16.1.1
      host server swout 172.16.2.80/24 02:00:00:00:22:80
      ip -n server route add default via 172.16.2.1
      machine router1 router2
      for n in 1 2; do
        plug router$n lan 02:00:00:00:21:0$n swin
        plug router$n wan 02:00:00:00:22:0$n swout
        ip -n router$n link set lan up
        ip -n router$n link set wan up
        ip -n router$n address add 172.16.1.$((n + 1))/24 dev lan
        ip -n router$n address add 172.16.2.$((n + 1))/24 dev wan
        on router$n sysctl -qw net.ipv4.ip_forward=1
        service start keepalived$n
      done
      say "Two routers stand between pc (172.16.1.20) and server (172.16.2.80). router1 has the"
      say "addresses 172.16.1.2 and 172.16.2.2, router2 has 172.16.1.3 and 172.16.2.3. They share"
      say "172.16.1.1 and 172.16.2.1. The settings are $RUN/pair/router1.conf and router2.conf"
      say "Try (after five seconds): run pc ping -c 3 172.16.2.80" ;;
    proxy)
      # A computer for visitors in the entrance hall. The router lets nothing
      # of it out. Whoever wants to see a web page from there has to ask the
      # proxy on files.
      command -v squid > /dev/null || die "the extra 'proxy' needs: apt install squid-openssl"
      proxy_files
      host kiosk sw1 192.168.10.50/24 02:00:00:00:10:50
      ip -n kiosk route add default via 192.168.10.1
      cp /etc/netns/laptop/hosts /etc/netns/laptop/resolv.conf /etc/netns/kiosk/
      on gw nft insert rule inet filter forward ip saddr 192.168.10.50 oifname "eth2" counter drop
      service start squid
      say "A new computer stands in the entrance hall: kiosk (192.168.10.50). The router lets"
      say "nothing of it out to the internet. The proxy on files (192.168.20.5, port 3128) may"
      say "fetch web pages for it. Its settings are $RUN/proxy/squid.conf"
      say "Try: run kiosk curl -x http://192.168.20.5:3128 https://www.harbor.example/" ;;
    cloud)
      # A rented network. vpc stands for everything that the provider hides
      # from its customers: all machines hang directly on it, and it answers
      # every ARP question itself. cloud.py turns the settings into rules.
      cloud_files
      machine vpc
      plug vpc wan 02:00:00:00:02:89 sw3
      ip -n vpc link set wan up
      ip -n vpc address add 192.0.2.89/24 dev wan
      ip -n vpc link add gate type dummy
      ip -n vpc link set gate up
      for s in 1 2; do ip -n vpc address add 10.50.$s.1/32 dev gate; done
      on vpc sysctl -qw net.ipv4.ip_forward=1
      while read -r s v n; do
        machine "$s"
        cable "$s" eth0 "02:00:00:00:50:$n" vpc "v-$s" 02:00:00:00:50:01
        ip -n "$s" link set eth0 up
        ip -n vpc link set "v-$s" up
        ip -n "$s" address add "$v/24" dev eth0
        ip -n "$s" route add default via "${v%.*}.1"
        on vpc sysctl -qw "net.ipv4.conf.v-$s.proxy_arp=1" "net.ipv4.neigh.v-$s.proxy_delay=0"
        ip -n vpc route add "$v/32" dev "v-$s"
        ip -n vpc neigh add "$v" lladdr "02:00:00:00:50:$n" nud permanent dev "v-$s"
        printf 'nameserver 192.0.2.53\n' > "/etc/netns/$s/resolv.conf"
        printf '127.0.0.1 localhost\n10.50.1.10 front\n10.50.2.10 app\n10.50.2.20 data\n' > "/etc/netns/$s/hosts"
      done <<'M'
front 10.50.1.10 11
natgw 10.50.1.5 05
app 10.50.2.10 21
data 10.50.2.20 22
M
      on natgw sysctl -qw net.ipv4.ip_forward=1
      on natgw nft -f - <<'NFT'
table ip nat {
  chain postrouting { type nat hook postrouting priority srcnat; masquerade; }
  chain forward { type filter hook forward priority filter; ct state invalid drop; }
}
NFT
      service reload cloud
      for s in data app front; do service start $s; done
      say "A small cloud has been rented beside the data centre: front (10.50.1.10, from outside"
      say "192.0.2.90) asks app (10.50.2.10), and app asks data (10.50.2.20). The settings of the"
      say "network are $RUN/cloud/cloud.conf. After a change: reload cloud"
      say "Try: run laptop curl http://192.0.2.90/price/tea" ;;
    *) die "no extra network called '$name'. There are: $EXTRAS $GUARD_EXTRAS" ;;
  esac
  printf '%s\n' "$name" >> $RUN/extras
}

# ----------------------------------------------------------------- check

# known MACHINE: stop with a list if there is no such machine.
known() {
  [ -e "/run/netns/$1" ] || die "no machine called '$1'. There are: $(ip netns list | cut -d' ' -f1 | sort | tr '\n' ' ')"
}

# works TEXT COMMAND...: run one test and print one line.
works() {
  local what=$1; shift
  if "$@" >/dev/null 2>&1; then say "  works        $what"; else say "  NOT WORKING  $what"; BAD=$((BAD + 1)); fi
}

answers()     { on "$1" ping -c 2 -i 0.2 -W 1 "$2"; }
name_gives()  { [ "$(on "$1" dig +short +time=2 +tries=1 "$2" A | head -n 1)" = "$3" ]; }
asked_directly() { [ "$(on laptop dig +short +time=2 +tries=1 @192.0.2.53 web.harbor.example A | head -n 1)" = 192.0.2.80 ]; }
# A name that nobody has asked for before, so that no cache can answer it.
# "No such name" from the real server is the proof that questions get out.
fresh_name()  { case $(on "$1" dig +time=2 +tries=1 "check-$RANDOM$RANDOM.harbor.example" A) in *"status: NXDOMAIN"*) ;; *) return 1 ;; esac; }
page()        { case $(on laptop curl -sS -m 5 "$@") in *Harbor*) ;; *) return 1 ;; esac; }
nothing_lost() { case $(on laptop ping -q -c 100 -i 0.01 -W 1 192.0.2.80) in *" 0% packet loss"*) ;; *) return 1 ;; esac; }
# The extra networks are worlds of their own and may use the same addresses,
# so only the machines of the lab itself are compared.
no_address_twice() {
  local h twice
  twice=$(for h in $HOSTS; do ip -n "$h" -4 -o address show scope global; done | awk '{print $4}' | cut -d/ -f1 | sort | uniq -d)
  [ -z "$twice" ]
}

# check: test what the people in the office need. It names what fails, not
# why. After a repair by hand, it is the proof that the repair is complete.
check() {
  BAD=0
  say "From the laptop:"
  works "the office router answers (192.168.10.1)"          answers laptop 192.168.10.1
  works "the file server answers (192.168.20.5)"            answers laptop 192.168.20.5
  works "the file server's SSH port is open"                on laptop nc -z -w 2 192.168.20.5 22
  works "the name web.harbor.example gives 192.0.2.80"      name_gives laptop web.harbor.example 192.0.2.80
  works "a name that no cache knows is answered"            fresh_name laptop
  works "the provider's name server answers the laptop directly" asked_directly
  works "the web server answers ping, IPv4"                 answers laptop 192.0.2.80
  works "the web server answers ping, IPv6"                 answers laptop 2001:db8:80::80
  works "a full-size packet of 1500 bytes gets through"     on laptop ping -c 2 -i 0.2 -W 1 -M "do" -s 1472 192.0.2.80
  works "none of 100 packets is lost"                       nothing_lost
  works "the page arrives by HTTP"                          page -4 http://192.0.2.80/
  works "the page arrives by HTTPS, IPv4"                   page -4 https://web.harbor.example/
  works "the page arrives by HTTPS, IPv6"                   page -6 https://web.harbor.example/
  works "20 MB arrive in under 8 seconds"                   on laptop curl -s -m 8 -o /dev/null http://192.0.2.80/big.bin
  say "From other machines:"
  works "the desk gets the page by HTTPS"                   on desk curl -sS -m 5 -o /dev/null https://web.harbor.example/
  works "the file server reaches the web server"            answers files 192.0.2.80
  works "the web server reaches the office's public address" answers web 203.0.113.2
  works "no address is in use twice"                        no_address_twice
  if [ "$BAD" != 0 ]; then
    say "$BAD of 18 tests fail."
    return 1
  fi
  if [ -e $RUN/fault ]; then
    say "All 18 tests pass, so the fault is repaired. It was:"
    explain "$(cat $RUN/fault)"
    rm -f $RUN/fault
  else
    say "All 18 tests pass."
  fi
}

# reach: every machine pings every other, all at the same time (IPv4).
reach() {
  local a b out names="laptop desk files gw isp1 isp2 web dns"
  local addresses="192.168.10.20 192.168.10.30 192.168.20.5 192.168.10.1 198.51.100.1 192.0.2.1 192.0.2.80 192.0.2.53"
  out=$(mktemp -d)
  for a in $names; do
    # shellcheck disable=SC2086
    set -- $addresses
    for b in $names; do
      if [ "$a" = "$b" ]; then echo . > "$out/$a-$b"
      else (if on "$a" ping -c 2 -i 0.3 -W 1 "$1" > /dev/null 2>&1; then echo yes; else echo -; fi) > "$out/$a-$b" & fi
      shift
    done
  done
  wait
  # shellcheck disable=SC2086
  { printf '%-8s' "" $names; echo
    for a in $names; do
      printf '%-8s' "$a"
      for b in $names; do printf '%-8s' "$(cat "$out/$a-$b")"; done
      echo
    done; } | sed 's/ *$//'
  rm -r "$out"
}

# --------------------------------------------------------------- commands

map() {
  cat <<'M'
  OFFICE                                      INTERNET                  DATA CENTRE

  laptop .20 --+
  desk   .30 --+-- sw1 ----+
  phone  dhcp -+           | eth0 .1
      192.168.10.0/24      |
                           gw ------------ isp1 ------------ isp2 -- sw3 --+-- web .80
      192.168.20.0/24      |   .2       .1      .1        .2   .1          +-- dns .53
                           | eth1 .1                              192.0.2.0/24
  files  .5 ------ sw2 ----+  203.0.113.0/29    198.51.100.0/30

  IPv6: office 2001:db8:10::/64 and 2001:db8:20::/64, data centre 2001:db8:80::/64
M
}

up() {
  [ ! -e $RUN/up ] || die "already up (use: fix, or down)"
  mkdir -p $RUN
  # Let the firewalls of the lab's machines write into the kernel's log.
  if sysctl -n net.netfilter.nf_log_all_netns > $RUN/log-switch 2>/dev/null; then
    sysctl -qw net.netfilter.nf_log_all_netns=1
  fi
  build_network
  build_firewall
  start_services
  touch $RUN/up
  say "The lab is up. Try: $0 run laptop ping -c 3 web.harbor.example"
}

down() {
  local h p all
  # The usual machines always, and what the list has besides. A build that was
  # interrupted leaves a short list, and what is not on it would stay for ever.
  all=$({ printf '%s\n' $HOSTS $SWITCHES; cat $RUN/machines 2>/dev/null || true; } | sort -u)
  [ ! -s $RUN/share/nfs.pid ] || (in_nfs rpc.nfsd 0) 2>/dev/null || true
  for h in $all; do
    for p in $(ip netns pids "$h" 2>/dev/null); do kill "$p" 2>/dev/null || true; done
  done
  sleep 0.3
  # What waits for a file server that is gone hears only this signal.
  for h in $all; do
    for p in $(ip netns pids "$h" 2>/dev/null); do kill -KILL "$p" 2>/dev/null || true; done
  done
  for h in $all; do
    ip netns del "$h" 2>/dev/null || true
    rm -rf "/etc/netns/$h"
  done
  ip link del nl-a 2>/dev/null || true   # a cable that an interrupted build has left lying around
  rmdir /etc/netns 2>/dev/null || true
  [ ! -e $RUN/radios ] || modprobe -r mac80211_hwsim 2>/dev/null || true
  [ ! -s $RUN/log-switch ] || sysctl -qw net.netfilter.nf_log_all_netns="$(cat $RUN/log-switch)" || true
  rm -rf $RUN
}

[ "$(id -u)" = 0 ] || die "run it with sudo: it creates network interfaces"
cmd=${1:-help}; [ $# = 0 ] || shift
# down and fix end every program on the machines. Typed in the shell of a
# machine, they would end themselves half way.
case $cmd in down|fix) [ -z "$(ip netns identify $$ 2>/dev/null)" ] || die "this shell belongs to the machine '$(ip netns identify $$)'. Leave it first: exit" ;; esac
case $cmd in
  up)     up ;;
  down)   down; say "The lab is gone." ;;
  fix)    down; up ;;
  map)    map ;;
  run)    [ $# -ge 2 ] || die "usage: run MACHINE COMMAND..."; h=$1; shift; known "$h"
          [ ! -d "$RUN/mail/$h" ] || export MAIL_CONFIG="$RUN/mail/$h"
          PATH="$RUN/bin:$PATH" exec ip netns exec "$h" "$@" ;;
  shell)  [ $# = 1 ] || die "usage: shell MACHINE"; known "$1"
          [ ! -d "$RUN/mail/$1" ] || export MAIL_CONFIG="$RUN/mail/$1"
          PATH="$RUN/bin:$PATH" PS1="$1\$ " exec ip netns exec "$1" bash --norc ;;
  check)  [ -e $RUN/up ] || die "build the lab first: up"
          if [ $# = 0 ]; then check; else one_of "$1" "$GUARD_EXTRAS" || die "check alone tests the office. The scenes are: $GUARD_EXTRAS"; guard_check "$1"; fi ;;
  reach)  [ -e $RUN/up ] || die "build the lab first: up"; reach ;;
  extra)  [ -e $RUN/up ] || die "build the lab first: up"
          [ $# = 1 ] || die "usage: extra NAME. There are: $EXTRAS"; extra "$1" ;;
  extras) for f in $EXTRAS $GUARD_EXTRAS; do say "$f"; done ;;
  start|stop|reload|restart)
          [ -e $RUN/up ] || die "build the lab first: up"
          [ $# = 1 ] || die "usage: $cmd SERVICE. The services are: $SERVICES, and with an extra: $EXTRA_SERVICES $GUARD_SERVICES"; service "$cmd" "$1" ;;
  faults) for f in $FAULTS; do say "$f"; done; say "And in the scenes of the security lessons (break SCENE FAULT):"; guard_faults ;;
  break)  [ -e $RUN/up ] || die "build the lab first: up"
          [ ! -e $RUN/fault ] || die "something is already broken. Repair it (check says when it works again), or: fix"
          if [ $# = 0 ]; then
            # shellcheck disable=SC2086
            fault "$(printf '%s\n' $FAULTS | shuf -n 1)"; say "Something is broken. Start from the laptop, and test IPv4 and IPv6 separately (curl -4, curl -6). When you know: reveal"
          elif one_of "$1" "$GUARD_EXTRAS"; then [ ! -e $RUN/guard-fault ] || die "a scene is broken already. Repair it (check NAME), or: fix"; guard_break "$@"
          else fault "$1"; explain "$1"; fi ;;
  reveal) if [ -e $RUN/guard-fault ]; then guard_reveal; exit; fi
          [ -e $RUN/fault ] || die "nothing is broken"; explain "$(cat $RUN/fault)" ;;
  *)      sed -n '2,33p' "$0" | sed 's/^# \{0,1\}//' ;;
esac
