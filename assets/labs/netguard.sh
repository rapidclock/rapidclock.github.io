#!/usr/bin/env bash
# netguard: the scenes of the security lessons, for the practice network.
#
# Put this file beside netlab.sh. You never start it yourself: netlab.sh reads
# it when you ask for one of its scenes.
#
#   sudo ./netlab.sh extra signed      build a scene (they are listed below)
#   sudo ./netlab.sh break signed      hide one of its faults for you to find
#   sudo ./netlab.sh check signed      test the scene, and say what fails
#   sudo ./netlab.sh reveal            say what is broken
#
#   signed    a name server whose zones are signed, and an office resolver on
#             files that checks the signatures and filters bad names.
#             Needs: apt install faketime (for one of its faults)
#   login     a switch whose sockets stay dead until somebody has logged in,
#             and the server that decides who may.
#             Needs: apt install freeradius freeradius-utils wpasupplicant
#   sensor    a machine that hears a copy of the traffic at two places, and
#             reports what fits its rules. Needs: apt install suricata jq
#
# Everything in here defends or tests. Where a lesson needs something to go
# wrong, the lab breaks its own settings, or sends harmless nonsense.

# shellcheck disable=SC2034
GUARD_EXTRAS="signed login sensor"
# shellcheck disable=SC2034
GUARD_SERVICES="resolver radius switchd leases staffwifi suricata badserver"

# ---------------------------------------------------------------- programs

# Every server program of a scene is started by a function launch_NAME, which
# ends in "become". Its process ID and its log are in $RUN/guard.
become() { # MACHINE COMMAND...: turn into this program, on this machine
  local ns=$1 free=(); shift
  ! aa-enabled -q 2>/dev/null || free=(aa-exec -p unconfined --)
  exec ip netns exec "$ns" "${free[@]}" setsid "$@"
}
guard_service() {
  local what=$1 name=$2 pid=$RUN/guard/$2.pid tries=0 sig=HUP
  [ -e "$RUN/guard/$name.here" ] || die "'$name' is not here yet. It comes with one of these: extra ${GUARD_EXTRAS// /, extra }"
  case $what in
    start)
      if [ -s "$pid" ] && kill -0 "$(cat "$pid")" 2>/dev/null; then die "$name is running already"; fi
      ("launch_$name") < /dev/null >> "$RUN/guard/$name.log" 2>&1 &
      echo $! > "$pid"
      while kill -0 "$(cat "$pid")" 2>/dev/null && ! "up_$name" > /dev/null 2>&1 && [ $tries -lt 50 ]; do sleep 0.2; tries=$((tries + 1)); done
      kill -0 "$(cat "$pid")" 2>/dev/null || die "$name did not start: $(tail -n 5 "$RUN/guard/$name.log")" ;;
    stop)
      if [ ! -s "$pid" ] || ! kill "$(cat "$pid")" 2>/dev/null; then say "$name was not running"; return 0; fi
      while kill -0 "$(cat "$pid")" 2>/dev/null && [ $tries -lt 25 ]; do sleep 0.2; tries=$((tries + 1)); done
      kill -KILL "$(cat "$pid")" 2>/dev/null || true
      rm -f "$pid" ;;
    reload)
      "test_$name" || die "$name keeps its old settings"
      # Most programs read their settings again after the signal HUP. For
      # Suricata, HUP means "begin new log files", and USR2 "read the rules".
      [ "$name" != suricata ] || sig=USR2
      kill -$sig "$(cat "$pid")" 2>/dev/null || die "$name is not running" ;;
    restart) guard_service stop "$name" > /dev/null; guard_service start "$name" ;;
  esac
}

# has NAME...: which programs a scene brings along.
has() { local s; mkdir -p "$RUN/guard" "$RUN/bin"; for s in "$@"; do : > "$RUN/guard/$s.here"; done; }

# ------------------------------------------------------------------ signed

G=$RUN/signed

launch_resolver() {
  local clock=()
  # A fault of this scene: a resolver whose clock is wrong.
  [ ! -s "$G/clock" ] || clock=(env LD_PRELOAD=/usr/lib/x86_64-linux-gnu/faketime/libfaketimeMT.so.1 "FAKETIME=$(cat "$G/clock")")
  become files "${clock[@]}" named -f -c "$G/resolver.conf"
}
up_resolver() { on files dig +short +time=1 +tries=1 @127.0.0.1 . SOA; }
test_resolver() { named-checkconf -z "$G/resolver.conf" > "$G/said" 2>&1 || { cat "$G/said"; return 1; }; }

# sign: what the owner of a zone does.
sign() { # ZONE FILE FOLDER-OF-THE-KEYS [OPTIONS]
  local zone=$1 file=$2 keys=$3; shift 3
  dnssec-signzone -S -z -K "$keys" -d "$keys" -o "$zone" -N date "$@" -f "$file.signed" "$file" > "$G/said" 2>&1 ||
    die "signing failed: $(cat "$G/said")"
}

# The two zones above ours belong to others. They were signed long before us.
sign_parents() {
  (cd $RUN/named && sign example example.zone "$G/keys" -e +31536000)
  sed -i '/^example\..*IN DS/d' $RUN/named/root.zone
  cat "$G/keys/dsset-example." >> $RUN/named/root.zone
  (cd $RUN/named && sign . root.zone "$G/keys" -e +31536000)
}

filter_list() {
  cat > $G/filter.zone <<'Z'
; Names that nobody in the office shall reach. "CNAME ." means: say that the
; name does not exist. The names stand here without their last dot.
$TTL 60
@                      IN SOA localhost. hostmaster.localhost. 1 3600 900 604800 60
@                      IN NS  localhost.
badfonts.example       IN CNAME .
*.badfonts.example     IN CNAME .
Z
}

signed_files() {
  local z key
  mkdir -p $G/keys
  for z in . example; do dnssec-keygen -q -a ECDSAP256SHA256 -f KSK -K $G/keys "$z" > /dev/null; done
  # Four entries that somebody made long ago, for the lesson's last part.
  cat >> $RUN/named/harbor.zone <<'Z'
promo   IN CNAME harbor-summer.shops.example.
status  IN CNAME harbor.status-page.example.
old     IN A   192.0.2.88
Z
  cat >> $RUN/named/example.zone <<'Z'
harbor.status-page.example. IN A 192.0.2.80
*.tidewater.example. 5 IN TXT "ok"
*.badfonts.example. IN A 192.0.2.88
tidewater.example. IN A 192.0.2.88
cdn-tiles.example. IN A 192.0.2.80
*.cdn-tiles.example. IN A 192.0.2.80
*.lookup.filecheck.example. IN A 127.0.0.1
Z
  sign_parents
  sed -i -e 's/"root.zone"/"root.zone.signed"/' -e 's/"example.zone"/"example.zone.signed"/' $RUN/named/named.conf
  # The provider's resolver answers encrypted questions, too.
  (cd $RUN/tls && openssl req -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -subj /CN=resolver.isp2.example \
     -addext subjectAltName=DNS:resolver.isp2.example,IP:192.0.2.53 -keyout dns.key -out dns.csr
   openssl x509 -req -in dns.csr -CA ca.crt -CAkey ca.key -CAcreateserial -days 90 -copy_extensions copy -out dns.crt) > /dev/null 2>&1
  sed -i -e "s|^options {|tls lab { cert-file \"$RUN/tls/dns.crt\"; key-file \"$RUN/tls/dns.key\"; };\nhttp lab { endpoints { \"/dns-query\"; }; };\noptions { listen-on port 853 tls lab { any; }; listen-on port 443 tls lab http lab { any; };|" $RUN/named/named.conf

  key=$(dnssec-dsfromkey -2 "$(ls $G/keys/K.+*.key)" | sed 's/^\. IN DS \([0-9]*\) \([0-9]*\) \([0-9]*\) \(.*\)/. static-ds \1 \2 \3 "\4";/')
  printf 'trust-anchors { %s };\n' "$key" > $G/root.key
  cat > $G/resolver.conf <<C
# The office's resolver. On a server of your own: /etc/bind/named.conf
options {
  directory "$G"; pid-file none; session-keyfile "$G/session.key"; managed-keys-directory "$G";
  listen-on { 127.0.0.1; 192.168.20.5; }; listen-on-v6 { none; };
  recursion yes;
  allow-recursion { 127.0.0.0/8; 192.168.0.0/16; };
  dnssec-validation yes;
  validate-except { "harbor.internal"; };
  response-policy { zone "filter"; } min-update-interval 1;
  empty-zones-enable no;
};
# The one key that has to be known beforehand: that of the root.
include "$G/root.key";
zone "."               { type hint; file "$RUN/named/hints"; };
zone "harbor.internal" { type forward; forward only; forwarders { 192.168.20.1; }; };
zone "filter"          { type primary; file "$G/filter.zone"; };
key office { algorithm hmac-sha256; secret "$(openssl rand -base64 32)"; };
controls { inet 127.0.0.1 port 953 allow { 127.0.0.1; } keys { office; }; };
logging {
  channel questions { file "$G/queries.log"; print-time iso8601; };
  channel checks    { file "$G/checks.log"; severity debug 3; print-time iso8601; };
  channel filtered  { file "$G/filtered.log"; print-time iso8601; };
  category queries { questions; };
  category dnssec  { checks; };
  category rpz     { filtered; };
};
C
  filter_list
  { grep '^key office' $G/resolver.conf
    printf 'options { default-key office; default-server 127.0.0.1; };\n'; } > $G/rndc.conf
  printf '#!/bin/sh\nexec /usr/sbin/rndc -c %s/rndc.conf "$@"\n' $G > $RUN/bin/rndc
  sed "s|@RUN@|$RUN|g" > $RUN/bin/registrar <<'S'
#!/bin/bash
# registrar: what you click together on the web page of the company where you
# rent your name. It puts the "DS" of your zone into the zone above.
#   registrar show            what the zone above says about yours
#   registrar set FILE        replace it by the lines of FILE
#   registrar remove          take it out: "this zone is not signed"
cd @RUN@/named || exit 1
case $1 in
  show)   grep '^harbor\.example\..*IN DS' example.zone || echo "No DS for harbor.example: the world takes it for unsigned." ; exit ;;
  set)    [ -s "$2" ] || { echo "registrar: which file?"; exit 1; }
          grep -q '^harbor\.example\..*IN DS' "$2" || { echo "registrar: there is no DS line for harbor.example in $2"; exit 1; }
          sed -i '/^harbor\.example\..*IN DS/d' example.zone; cat "$2" >> example.zone ;;
  remove) sed -i '/^harbor\.example\..*IN DS/d' example.zone ;;
  *)      sed -n '2,6s/^# \{0,1\}//p' "$0"; exit 1 ;;
esac
dnssec-signzone -S -z -K @RUN@/signed/keys -d @RUN@/signed/keys -o example -N date -e +31536000 -f example.zone.signed example.zone > /dev/null 2>&1 &&
  kill -HUP "$(cat pid)" && echo "Done. The zone above is published."
S
  sed "s|@RUN@|$RUN|g" > $RUN/bin/office-day <<'P'
#!/usr/bin/env python3
# office-day: what the desk asks for on an ordinary day, in half a minute.
# Some of it only looks strange, and some of it is strange. It sends nothing
# but nonsense: the long names are random numbers.
import random
import subprocess

random.seed(4)
hexa = lambda n: "".join(random.choice("0123456789abcdef") for _ in range(n))
b32 = lambda n: "".join(random.choice("abcdefghijklmnopqrstuvwxyz234567") for _ in range(n))
ask = []
ask += [("www.harbor.example", "A")] * 6 + [("web.harbor.example", "AAAA")] * 3 + [("files.harbor.internal", "A")] * 9
ask += [(f"t{random.randrange(8)}.cdn-tiles.example", "A") for _ in range(24)]
ask += [(f"{hexa(32)}.lookup.filecheck.example", "A") for _ in range(12)]
ask += [(f"{b32(52)}.{b32(24)}.tidewater.example", "TXT") for _ in range(40)]
random.shuffle(ask)
for name, kind in ask:
    subprocess.run(["dig", "+short", "+time=1", "+tries=1", name, kind], capture_output=True)
print(len(ask), "questions asked")
P
  chmod +x $RUN/bin/*
}

new_key() {
  rm -f $RUN/named/Kharbor.example.+*
  (cd $RUN/named && dnssec-keygen -q -k default harbor.example > /dev/null)
}
# Our own zone, signed, with its DS in the zone above.
signed_all() {
  ls $RUN/named/Kharbor.example.+*.key > /dev/null 2>&1 || new_key
  (cd $RUN/named && sign harbor.example harbor.zone . "$@")
  sed -i 's/"harbor.zone"/"harbor.zone.signed"/' $RUN/named/named.conf
  $RUN/bin/registrar set dsset-harbor.example. > /dev/null
}

extra_signed() {
  local h s
  for s in dnssec-signzone rndc delv; do command -v $s > /dev/null || die "the extra 'signed' needs: apt install bind9 bind9-utils bind9-dnsutils"; done
  has resolver
  signed_files
  service restart named
  : > $G/clock
  guard_service start resolver
  for h in laptop desk files; do
    sed 's/^nameserver.*/nameserver 192.168.20.5/' "/etc/netns/$h/resolv.conf" > $G/said
    cat $G/said > "/etc/netns/$h/resolv.conf"
  done
  say "The root and the zone \"example\" are signed now, as in real life. harbor.example is not: that is"
  say "your part. files (192.168.20.5) is the office's own resolver. It checks signatures, filters bad"
  say "names and writes down every question. Its settings are $G/resolver.conf"
  say "Try: run laptop dig +dnssec example SOA"
}

# shellcheck disable=SC2034
FAULTS_signed="expired-signature wrong-ds unsigned-move edited-by-hand resolver-clock filtered-name"
fault_signed() {
  # Whatever the reader has tried before, a fault begins from the same state.
  : > $G/clock; filter_list; rm -f $G/*.nta $RUN/named/harbor.zone.{signed,signed.jnl,jbk}
  sed -i 's/zone "harbor\.example" {.*/zone "harbor.example" { type primary; file "harbor.zone"; allow-transfer { none; }; }; };/' $RUN/named/named.conf
  case $1 in
    expired-signature) signed_all -P -s 20261101000000 -e 20261201000000 ;;
    wrong-ds)          signed_all
                       new_key; (cd $RUN/named && sign harbor.example harbor.zone .) ;;
    unsigned-move)     signed_all; sed -i 's/"harbor.zone.signed"/"harbor.zone"/' $RUN/named/named.conf ;;
    edited-by-hand)    signed_all
                       sed -i '/^www\.harbor\.example\./,/RRSIG/s/CNAME\([[:space:]]*\)web\.harbor/CNAME\1mail.harbor/' $RUN/named/harbor.zone.signed ;;
    resolver-clock)    command -v faketime > /dev/null || die "this fault needs: apt install faketime"
                       signed_all; echo '-400d' > $G/clock ;;
    filtered-name)     signed_all; printf 'harbor.example         IN CNAME .\n*.harbor.example       IN CNAME .\n' >> $G/filter.zone ;;
    *)                 return 1 ;;
  esac
  service restart named
  guard_service restart resolver
}
explain_signed() {
  case $1 in
    expired-signature) say "The signatures of harbor.example ended on 1 December, and nobody has signed the zone again." ;;
    wrong-ds)          say "harbor.example has a new key, and the zone above still names the old one." ;;
    unsigned-move)     say "harbor.example is served without signatures now, and the zone above still says that it is signed." ;;
    edited-by-hand)    say "Somebody has changed www in the signed file with an editor. Its signature does not fit any more." ;;
    resolver-clock)    say "The office resolver's clock is more than a year behind, so every signature seems to come from the future." ;;
    filtered-name)     say "The office's own filter list blocks harbor.example." ;;
  esac
}

answer() { on "$1" dig +short +time=3 +tries=1 "$2" "$3" | grep -v '\.$' | head -n 1; }
gives()  { [ "$(answer "$1" "$2" "$3")" = "$4" ]; }
proved() { on laptop dig +time=3 +tries=1 "$1" A | grep -q '^;; flags:[^;]* ad[ ;]'; }
refused_name() { on laptop dig +time=3 +tries=1 "$1" A | grep -q 'status: NXDOMAIN'; }
fits_ds() {
  local want have
  want=$(on laptop dig +short +time=3 @192.0.2.102 harbor.example DS | cut -d' ' -f1 | sort)
  have=$(on laptop dig +noall +answer +time=3 @192.0.2.103 harbor.example DNSKEY | dnssec-dsfromkey -2 -f - harbor.example 2>/dev/null | cut -d' ' -f4 | sort)
  [ -n "$want" ] && [ "$want" = "$have" ]
}
lasts() {
  local end
  end=$(on laptop dig +short +time=3 @192.0.2.103 harbor.example SOA +dnssec | awk '$1 == "SOA" {print $5}')
  [ -n "$end" ] && [ "$end" -gt "$(date -u -d '+3 days' +%Y%m%d%H%M%S)" ]
}
check_signed() {
  works "the office resolver knows www.harbor.example"          gives laptop www.harbor.example A 192.0.2.80
  works "and web.harbor.example, IPv6"                          gives laptop web.harbor.example AAAA 2001:db8:80::80
  works "it has checked the signature of www.harbor.example"    proved www.harbor.example
  works "it has checked the zone above, too"                    proved a.nic.example
  works "the DS in the zone above belongs to our key"           fits_ds
  works "our signatures last for at least three more days"      lasts
  works "the inside name files.harbor.internal still works"     gives laptop files.harbor.internal A 192.168.20.5
  works "a bad name is still filtered (badfonts.example)"       refused_name www.badfonts.example
}

# ------------------------------------------------------------------- login

J=$RUN/login

launch_radius()  { become radius freeradius -f -l stdout -n radius -d "$J/radius"; }
up_radius()      { [ -n "$(on radius ss -Hlun sport = :1812)" ]; }
test_radius()    { on radius freeradius -C -n radius -d "$J/radius" > "$J/said" 2>&1 || { grep -i 'error\|failed\|:[0-9]*\]' "$J/said" | head -n 5; return 1; }; }
launch_switchd() { become access python3 -u "$J/switchd.py" "$J/switch.conf"; }
up_switchd()     { grep -q ready "$RUN/guard/switchd.log"; }
test_switchd()   { python3 "$J/switchd.py" "$J/switch.conf" test; }
launch_leases()  { become core dnsmasq -k -C "$J/leases.conf"; }
up_leases()      { [ -n "$(on core ss -Hlun sport = :67)" ]; }
test_leases()    { dnsmasq --test -C "$J/leases.conf" > /dev/null 2>&1; }

launch_staffwifi() { become ap hostapd "$J/ap.conf"; }
up_staffwifi()   { grep -q AP-ENABLED "$RUN/guard/staffwifi.log"; }
test_staffwifi() { :; }

login_files() {
  local who
  mkdir -p $J/radius $J/certs
  (cd $J/certs || exit
   server_certificate +825
   openssl req -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -subj "/CN=till" -keyout till.key -out till.csr
   openssl x509 -req -in till.csr -CA $RUN/tls/ca.crt -CAkey $RUN/tls/ca.key -CAcreateserial -days 365 \
     -extfile <(echo extendedKeyUsage=clientAuth) -out till.crt) > /dev/null 2>&1
  cat > $J/radius/radius.conf <<C
# The login server. On a server of your own this is spread over many files in
# /etc/freeradius/3.0. Here it stands on one page.
prefix = /usr
logdir = $J
run_dir = $J
libdir = /usr/lib/freeradius
pidfile = $J/radius.pid
log {
  destination = stdout
  auth = yes
}
security {
  reject_delay = 1
  require_message_authenticator = yes
}

# Who may ask? The switch and the access point, each with a secret of its own.
client access {
  ipaddr = 10.1.99.2
  secret = seven-red-boats
}
client ap {
  ipaddr = 10.1.99.3
  secret = two-old-anchors
}

modules {
  files {
    filename = $J/radius/people
  }
  mschap {
  }
  eap {
    default_eap_type = peap
    tls-config common {
      certificate_file = $J/certs/server.crt
      private_key_file = $J/certs/server.key
      ca_file = $RUN/tls/ca.crt
      tls_min_version = "1.2"
      tls_max_version = "1.2"
      ecdh_curve = ""
    }
    tls {
      tls = common
    }
    # A tunnel first, and the password inside it.
    peap {
      tls = common
      default_eap_type = mschapv2
      virtual_server = inner
      copy_request_to_tunnel = yes
      use_tunneled_reply = yes
    }
    mschapv2 {
    }
  }
}
server outer {
  listen {
    type = auth
    ipaddr = 10.1.99.5
    port = 1812
  }
  authorize {
    files
    eap
  }
  authenticate {
    eap
  }
}
server inner {
  authorize {
    files
    mschap
    eap
  }
  authenticate {
    eap
    mschap
  }
}
C
  cp /etc/freeradius/3.0/dictionary $J/radius/dictionary 2> /dev/null || printf '$INCLUDE /usr/share/freeradius/dictionary\n' > $J/radius/dictionary
  people_file
  cat > $J/switch.conf <<C
# The settings of the access switch, as far as they are about the login.
server      = 10.1.99.5
secret      = seven-red-boats
# Which network gets somebody who can't log in, or whom the server refuses?
guest-vlan  = 20
# And if the server does not answer? A number: this network. none: no network.
server-dead = none
# How long does a silent device have until its hardware address is asked for?
wait        = 6
C
  cat > $J/leases.conf <<C
port=0
no-resolv
bind-interfaces
interface=eth0.10,eth0.20,eth0.30
dhcp-range=set:staff,10.1.10.100,10.1.10.150,1h
dhcp-range=set:guests,10.1.20.100,10.1.20.150,1h
dhcp-range=set:printers,10.1.30.100,10.1.30.150,1h
dhcp-leasefile=$J/leases
log-facility=-
C
  for who in ann bert; do
    cat > $J/$who.conf <<C
# On a laptop of your own, the network settings write this file.
ctrl_interface=$J/ctrl-$who
ap_scan=0
network={
  key_mgmt=IEEE8021X
  eapol_flags=0
  eap=PEAP
  phase2="auth=MSCHAPV2"
  identity="$who"
  password="$(awk -v w="$who" '$1 == w { gsub(/"/, ""); print $4 }' $J/radius/people)"
  # Who must be at the other end? Without these two lines: anybody.
  ca_cert="$RUN/tls/ca.crt"
  domain_match="radius.harbor.internal"
}
C
  done
  cat > $J/till.conf <<C
ctrl_interface=$J/ctrl-till
ap_scan=0
network={
  key_mgmt=IEEE8021X
  eapol_flags=0
  eap=TLS
  identity="till"
  client_cert="$J/certs/till.crt"
  private_key="$J/certs/till.key"
  ca_cert="$RUN/tls/ca.crt"
  domain_match="radius.harbor.internal"
}
C
  cat > $J/ap.conf <<C
# The access point. It has no list of passwords: it asks the same server.
interface=wlan0
driver=nl80211
ssid=Harbor-Staff
hw_mode=g
channel=6
wpa=2
wpa_key_mgmt=WPA-EAP
rsn_pairwise=CCMP
ieee80211w=1
ieee8021x=1
own_ip_addr=10.1.99.3
nas_identifier=ap
auth_server_addr=10.1.99.5
auth_server_port=1812
auth_server_shared_secret=two-old-anchors
# The server names the network, as it does for the switch.
dynamic_vlan=2
vlan_tagged_interface=eth0
vlan_file=$J/ap.vlans
C
  echo '* wlan0.#' > $J/ap.vlans
  sed -e 's/key_mgmt=IEEE8021X/ssid="Harbor-Staff"\n  scan_ssid=1\n  key_mgmt=WPA-EAP\n  ieee80211w=1/' -e '/eapol_flags\|ap_scan/d' \
    -e "s/ctrl-bert/ctrl-tablet/" $J/bert.conf > $J/tablet.conf
  switchd_file
  sed "s|@J@|$J|g" > $RUN/bin/plug-in <<'S'
#!/bin/bash
# plug-in: what a computer does when its cable goes in. It logs in, if there
# is a file with its settings, and then it asks for an address.
me=$(ip netns identify $$); card=eth0; driver=wired
[ ! -e /sys/class/net/wlan0 ] || { card=wlan0; driver=nl80211; }
pkill -F @J@/$me.pid 2> /dev/null; pkill -F @J@/$me-dhcp.pid 2> /dev/null; sleep 0.3
ip address flush dev $card; ip link set $card down; ip link set $card up
: > @J@/$me.log
if [ -e @J@/$me.conf ] && [ "$1" != silent ]; then
  wpa_supplicant -B -D $driver -i $card -c @J@/$me.conf -f @J@/$me.log -P @J@/$me.pid > /dev/null
  tries=2
  for i in $(seq 60); do grep -q 'EAP-SUCCESS\|EAP-FAILURE' @J@/$me.log && tries=9 && break; sleep 0.25; done
fi
for i in $(seq ${tries:-9}); do
  timeout 3 dhclient -1 -pf @J@/$me-dhcp.pid -lf @J@/$me.leases $card > /dev/null 2>&1
  ip -4 -br address show dev $card | grep -q / && break
done
address=$(ip -4 -br address show dev $card | awk '{ print $3 }')
[ -n "$address" ] && echo "I have the address $address" || echo "I have no address."
S
  chmod +x $RUN/bin/plug-in
}

server_certificate() { # DAYS, may be negative
  openssl req -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -subj "/CN=radius.harbor.internal" \
    -keyout server.key -out server.csr
  if [ "$1" = -1 ]; then
    [ -f $RUN/tls/ca.cnf ] || old_certificate
    printf 'subjectAltName=DNS:radius.harbor.internal\nextendedKeyUsage=serverAuth\n' > server.ext
    (cd $RUN/tls && openssl ca -batch -config ca.cnf -cert ca.crt -keyfile ca.key -in $J/certs/server.csr -extfile $J/certs/server.ext \
      -startdate 20250601000000Z -enddate 20261201000000Z -notext -out $J/certs/server.crt)
  else
    openssl x509 -req -in server.csr -CA $RUN/tls/ca.crt -CAkey $RUN/tls/ca.key -CAcreateserial -days "${1#+}" \
      -extfile <(printf 'subjectAltName=DNS:radius.harbor.internal\nextendedKeyUsage=serverAuth\n') -out server.crt
  fi
}

people_file() {
  cat > $J/radius/people <<'C'
# Who may come in, and into which network? The three lines below a name are
# sent to the switch: "a VLAN, on Ethernet, with this number".
ann   Cleartext-Password := "green-harbour-lamp"
      Tunnel-Type = VLAN, Tunnel-Medium-Type = IEEE-802, Tunnel-Private-Group-Id = "10"
bert  Cleartext-Password := "slow-morning-ferry"
      Tunnel-Type = VLAN, Tunnel-Medium-Type = IEEE-802, Tunnel-Private-Group-Id = "10"
# A machine with a certificate. It has no password.
till  Auth-Type := EAP
      Tunnel-Type = VLAN, Tunnel-Medium-Type = IEEE-802, Tunnel-Private-Group-Id = "10"
# A printer can't log in. Its hardware address has to do.
02000000a104  Auth-Type := Accept
      Tunnel-Type = VLAN, Tunnel-Medium-Type = IEEE-802, Tunnel-Private-Group-Id = "30"
C
}

switchd_file() {
  cat > $J/switchd.py <<'PY'
"""switchd: the part of a switch that guards its sockets (IEEE 802.1X).

It understands nothing of the login itself. It takes what the computer says
out of an Ethernet frame, puts it into a question to the login server, and
carries the answer back. At the end the server says yes or no, and names a
network. Then the switch opens the socket into this network.
"""
import hashlib
import hmac
import os
import select
import socket
import struct
import subprocess
import sys
import time

NEAREST_BRIDGE = bytes.fromhex("0180c2000003")   # "to whatever is at the end of this cable"
EAPOL = 0x888E
SAYS = {1: "ask", 2: "accept", 3: "reject", 11: "challenge"}


def settings(path):
    found = {}
    for number, line in enumerate(open(path), 1):
        line = line.split("#")[0].strip()
        if line:
            name, equals, value = line.partition("=")
            if not equals or name.strip() not in ("server", "secret", "guest-vlan", "server-dead", "wait"):
                sys.exit(f"{path}, line {number}: I don't understand '{line}'")
            found[name.strip()] = value.strip()
    return found


def log(text):
    print(time.strftime("%H:%M:%S"), text, flush=True)


def bridge(*words):
    subprocess.run(["bridge", *words], capture_output=True)


class Socket:
    def __init__(self, name):
        self.name, self.mac, self.vlan = name, None, None
        self.wire = socket.socket(socket.AF_PACKET, socket.SOCK_RAW, socket.htons(EAPOL))
        self.wire.bind((name, EAPOL))
        self.own = self.wire.getsockname()[4]
        self.close("nobody has logged in")

    def close(self, why):
        bridge("link", "set", "dev", self.name, "locked", "on", "learning", "off")
        if self.vlan:
            bridge("vlan", "del", "dev", self.name, "vid", self.vlan)
            bridge("fdb", "del", self.mac, "dev", self.name, "master", "vlan", self.vlan)
            log(f"{self.name}: closed ({why})")
        self.vlan, self.user, self.state, self.asked = None, None, b"", 0
        self.question = self.answer_to = None
        self.since, self.number = time.time(), 0

    def open(self, vlan, why):
        self.vlan, self.question = vlan, None
        bridge("vlan", "add", "dev", self.name, "vid", vlan, "pvid", "untagged")
        bridge("fdb", "replace", self.mac, "dev", self.name, "master", "static", "vlan", vlan)
        log(f"{self.name}: open for {self.mac} in VLAN {vlan} ({why})")

    def send(self, kind, body=b""):
        self.wire.send(NEAREST_BRIDGE + self.own + struct.pack("!HBBH", EAPOL, 2, kind, len(body)) + body)

    def who_are_you(self):
        self.number = (self.number + 1) % 256
        self.send(0, struct.pack("!BBHB", 1, self.number, 5, 1))


class Switch:
    def __init__(self, conf, names):
        self.conf = conf
        self.sockets = {name: Socket(name) for name in names}
        self.server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.server.connect((conf["server"], 1812))
        self.waiting, self.count = {}, 0

    def ask(self, port, user, eap=None):
        """One question to the login server, in the form that RADIUS wants."""
        self.count = (self.count + 1) % 256
        secret, nonce = self.conf["secret"].encode(), os.urandom(16)
        put = lambda kind, value: bytes([kind, len(value) + 2]) + value
        body = put(1, user.encode()) + put(5, struct.pack("!I", int(port.name[-1]))) + put(61, struct.pack("!I", 15))
        body += put(4, socket.inet_aton(self.server.getsockname()[0])) + put(31, port.mac.replace(":", "-").upper().encode())
        if eap is None:                               # a device that can't log in: only its address
            body += put(6, struct.pack("!I", 10))
        else:
            for i in range(0, len(eap), 253):
                body += put(79, eap[i:i + 253])
            if port.state:
                body += put(24, port.state)
        head = struct.pack("!BBH16s", 1, self.count, 20 + len(body) + 18, nonce)
        proof = hmac.new(secret, head + body + put(80, bytes(16)), hashlib.md5).digest()
        port.question = head + body + put(80, proof)
        self.waiting[self.count] = (port, nonce)
        port.asked, port.tries = time.time(), 1
        self.knock(port)

    def knock(self, port):
        try:
            self.server.send(port.question)
        except OSError:
            pass                                      # "nobody listens at this port": the same as silence

    def answer(self, data):
        kind, number, length, proof = struct.unpack("!BBH16s", data[:20])
        port, nonce = self.waiting.pop(number, (None, None))
        if port is None or port.question is None:
            return
        body = data[20:length]
        if hashlib.md5(data[:4] + nonce + body + self.conf["secret"].encode()).digest() != proof:
            log(f"{port.name}: an answer from {self.conf['server']} that is not signed with our secret. Ignored")
            self.waiting[number] = (port, nonce)
            return
        eap, vlan, port.state, i = b"", None, b"", 0
        while i < len(body):
            t, size = body[i], body[i + 1]
            value = body[i + 2:i + size]
            i += size
            if t == 79:
                eap += value
            elif t == 24:
                port.state = value
            elif t == 81:
                vlan = value.lstrip(b"\x00").decode()
        port.question = None
        if eap:
            port.send(0, eap)
        if SAYS.get(kind) == "accept":
            port.open(vlan or self.conf["guest-vlan"], f"the server accepts '{port.user}'")
        elif SAYS.get(kind) == "reject":
            log(f"{port.name}: the server refuses '{port.user}' ({port.mac})")
            self.other_way(port)

    def other_way(self, port):
        if self.conf["guest-vlan"] != "none":
            port.open(self.conf["guest-vlan"], "the network for strangers")

    def heard(self, port, frame):
        port.mac = frame[6:12].hex(":")
        kind, length = frame[15], struct.unpack("!H", frame[16:18])[0]
        eap = frame[18:18 + length]
        if kind == 1:                                 # "hello, I would like to log in"
            if port.vlan:
                port.close("a new login begins")
            port.state = b""
            port.who_are_you()
        elif kind == 2:
            port.close("it has logged out")
        elif kind == 0 and len(eap) >= 5 and eap[0] == 2:
            if eap[4] == 1:                           # its name
                port.user = eap[5:].decode(errors="replace")
                port.state = b""
                log(f"{port.name}: {port.mac} says it is '{port.user}'. I ask {self.conf['server']}")
            self.ask(port, port.user or "", eap)

    def silent(self, port, frame):
        """A frame of a device that has not logged in. We only look at who it is."""
        port.mac = frame[6:12].hex(":")

    def tick(self):
        for port in self.sockets.values():
            up = open(f"/sys/class/net/{port.name}/carrier").read().strip() == "1" if self.is_up(port) else False
            if not up:
                if port.vlan:
                    port.close("the cable is out")
                port.mac, port.since = None, time.time()
                continue
            if port.question and time.time() - port.asked > 3 * port.tries:
                port.tries += 1
                if port.tries <= 3:
                    self.knock(port)
                else:
                    port.question = None
                    dead = self.conf["server-dead"]
                    log(f"{port.name}: no answer from {self.conf['server']} to three questions. server-dead = {dead}")
                    if dead != "none":
                        port.open(dead, "the login server is dead")
                    port.since = time.time()
            elif not port.vlan and not port.question and not port.user and port.mac:
                if time.time() - port.since > float(self.conf["wait"]):
                    port.user = port.mac.replace(":", "")
                    log(f"{port.name}: {port.mac} does not log in. I ask for its hardware address")
                    self.ask(port, port.user)

    @staticmethod
    def is_up(port):
        try:
            open(f"/sys/class/net/{port.name}/carrier").read()
            return True
        except OSError:
            return False


conf = settings(sys.argv[1])
if len(sys.argv) > 2:
    sys.exit()
ports = sorted(n for n in os.listdir("/sys/class/net") if n.startswith("port"))
switch = Switch(conf, ports)
# Every frame, to learn the address of a device that says nothing about a login.
ears = socket.socket(socket.AF_PACKET, socket.SOCK_RAW, socket.htons(3))
log(f"ready: {', '.join(ports)}, login server {conf['server']}")
last = 0
while True:
    ready, _, _ = select.select([switch.server, ears] + [p.wire for p in switch.sockets.values()], [], [], 0.5)
    for s in ready:
        try:
            frame, where = s.recvfrom(4096)
        except OSError:                     # a cable was pulled, or the server is off
            continue
        if s is switch.server:
            switch.answer(frame)
        elif s is ears:
            port = switch.sockets.get(where[0])
            if port and where[2] != socket.PACKET_OUTGOING and frame[12:14] != b"\x88\x8e" and not port.vlan:
                switch.silent(port, frame)
        elif where[2] != socket.PACKET_OUTGOING:
            switch.heard(next(p for p in switch.sockets.values() if p.wire is s), frame)
    if time.time() - last > 0.5:
        switch.tick()
        last = time.time()
PY
}

extra_login() {
  local n=0 h v
  for h in freeradius wpa_supplicant dhclient; do command -v $h > /dev/null || die "the extra 'login' needs: apt install freeradius freeradius-utils wpasupplicant isc-dhcp-client"; done
  has radius switchd leases
  machine access core radius ann bert till printer visitor intranet
  login_files
  ip -n access link add br0 type bridge vlan_filtering 1 stp_state 0 mcast_snooping 0 vlan_default_pvid 0
  ip -n access link set br0 up
  # Five sockets in the rooms, all of them dead.
  for h in ann bert till printer visitor; do
    n=$((n + 1))
    cable $h eth0 02:00:00:00:a1:0$n access port$n -
    ip -n access link set port$n master br0 up
    : > /etc/netns/$h/resolv.conf
  done
  # Behind the switch: the router, the login server and a page for the staff.
  cable core eth0 02:00:00:00:a0:01 access trunk -
  cable radius eth0 02:00:00:00:a0:05 access server -
  cable intranet eth0 02:00:00:00:a0:80 access inside -
  for h in trunk server inside; do ip -n access link set $h master br0 up; done
  ip -n core link set eth0 up
  for v in 10 20 30 99; do
    on access bridge vlan add dev trunk vid $v
    ip -n core link add link eth0 name eth0.$v type vlan id $v
    ip -n core address add 10.1.$v.1/24 dev eth0.$v
    ip -n core link set eth0.$v up
  done
  on access bridge vlan add dev server vid 99 pvid untagged
  on access bridge vlan add dev inside vid 10 pvid untagged
  on access bridge vlan add dev br0 vid 99 self
  ip -n access link add link br0 name manage type vlan id 99
  ip -n access link set manage up
  ip -n access address add 10.1.99.2/24 dev manage
  ip -n radius link set eth0 up; ip -n radius address add 10.1.99.5/24 dev eth0; ip -n radius route add default via 10.1.99.1
  ip -n intranet link set eth0 up; ip -n intranet address add 10.1.10.80/24 dev eth0; ip -n intranet route add default via 10.1.10.1
  on core sysctl -qw net.ipv4.ip_forward=1
  # Staff may go everywhere, guests and printers nowhere inside.
  on core nft -f - <<'NFT'
table inet filter {
  chain forward {
    type filter hook forward priority filter; policy drop;
    ct state established,related accept
    iifname "eth0.10" accept
  }
}
NFT
  mkdir -p $J/www; echo '<h1>For staff only</h1>' > $J/www/index.html
  on intranet setsid python3 -m http.server 80 -d $J/www < /dev/null > /dev/null 2>&1 &
  for h in radius leases switchd; do guard_service start $h; done
  # An access point with a tablet, where the kernel can simulate radios.
  if command -v hostapd > /dev/null && command -v iw > /dev/null && [ ! -d /sys/module/mac80211_hwsim ] && modprobe -n mac80211_hwsim 2> /dev/null; then
    machine ap tablet
    cable ap eth0 02:00:00:00:a0:03 access wifi -
    ip -n access link set wifi master br0 up
    on access bridge vlan add dev wifi vid 99 pvid untagged
    for v in 10 20; do on access bridge vlan add dev wifi vid $v; done
    ip -n ap link set eth0 up; ip -n ap address add 10.1.99.3/24 dev eth0
    : > /etc/netns/tablet/resolv.conf
    if (radios ap tablet); then has staffwifi; guard_service start staffwifi
    else say "(So the access point stays off. Everything else works.)"; fi
  else say "(Without the access point. It needs: apt install hostapd iw linux-modules-extra-$(uname -r), and no other radios in use)"; fi
  say "A switch 'access' with five sockets: ann, bert, till, printer and visitor hang on it, and"
  say "every socket is dead until somebody has logged in. radius (10.1.99.5) decides who may, core is"
  say "the router, and intranet (10.1.10.80) has a page for the staff. ap is an access point, and"
  say "tablet a tablet with Bert's name. All files are in $J"
  say "Try: run visitor plug-in, then: run ann plug-in"
}

# shellcheck disable=SC2034
FAULTS_login="expired-certificate wrong-secret wrong-vlan server-gone new-printer till-certificate"
fault_login() {
  ip -n printer link set eth0 down; ip -n printer link set eth0 address 02:00:00:00:a1:04
  people_file
  sed -i 's/^secret .*/secret      = seven-red-boats/' $J/switch.conf
  (cd $J/certs && server_certificate +825
   openssl x509 -req -in till.csr -CA $RUN/tls/ca.crt -CAkey $RUN/tls/ca.key -CAcreateserial -days 365 \
     -extfile <(echo extendedKeyUsage=clientAuth) -out till.crt) > /dev/null 2>&1
  case $1 in
    expired-certificate) (cd $J/certs && server_certificate -1) > /dev/null 2>&1 ;;
    wrong-secret)        sed -i 's/^secret .*/secret      = seven-red-boat/' $J/switch.conf ;;
    wrong-vlan)          sed -i '/^ann /,/^bert /s/"10"/"20"/' $J/radius/people ;;
    server-gone)         ;;
    new-printer)         ip -n printer link set eth0 address 02:00:00:00:a1:44 ;;
    till-certificate)    (cd $RUN/tls && { [ -f ca.cnf ] || old_certificate; } &&
                          openssl ca -batch -config ca.cnf -cert ca.crt -keyfile ca.key -in $J/certs/till.csr -extfile <(echo extendedKeyUsage=clientAuth) \
                            -startdate 20251201000000Z -enddate 20261201000000Z -notext -out $J/certs/till.crt) > /dev/null 2>&1 ;;
    *)                   return 1 ;;
  esac
  guard_service restart radius; guard_service restart switchd
  [ "$1" != server-gone ] || guard_service stop radius
}
explain_login() {
  case $1 in
    expired-certificate) say "The login server's certificate ended on 1 December. The laptops refuse to give their password to it." ;;
    wrong-secret)        say "The switch and the login server do not have the same shared secret." ;;
    wrong-vlan)          say "The login server sends Ann into VLAN 20, the network of the guests." ;;
    server-gone)         say "The program on the login server is not running." ;;
    new-printer)         say "The printer has a new network card, and nobody has told the login server its hardware address." ;;
    till-certificate)    say "The till's own certificate ended on 1 December, so the login server refuses it." ;;
  esac
}
in_net()   { grep -q " 10\.1\.$2\." "$J/$1.said"; }
sees()     { on "$1" curl -s -m 3 http://10.1.10.80/ | grep -q staff; }
check_login() {
  local h
  say "Everybody pulls the cable out and plugs it in again. This takes half a minute."
  for h in ann bert till printer visitor $(! has_radio || echo tablet); do on $h $RUN/bin/plug-in > $J/$h.said 2>&1 & done
  wait
  works "Ann gets an address of the staff (10.1.10.x)"           in_net ann 10
  works "Bert, too"                                             in_net bert 10
  works "the till, too"                                         in_net till 10
  works "Ann sees the page for the staff"                       sees ann
  works "the till sees it"                                      sees till
  works "the printer gets an address of the printers (10.1.30.x)" in_net printer 30
  works "the visitor gets one of the guests (10.1.20.x)"         in_net visitor 20
  works "and does not see the page for the staff"               refused_page
  ! has_radio || works "the tablet gets an address of the staff over Wi-Fi"  in_net tablet 10
}
refused_page() { ! sees visitor; }
has_radio()    { [ -e /run/netns/tablet ] && on tablet ip link show wlan0 > /dev/null 2>&1; }

# ------------------------------------------------------------------ sensor
# A machine that listens: a copy of everything that goes to and from the office
# router, and a copy of everything at the company's server in the data centre.

S=$RUN/sensor

launch_suricata() {
  rm -f "$S/suricata.pid"; : > "$S/log/suricata.log"
  become sensor suricata -c "$S/suricata.yaml" --af-packet -l "$S/log" --pidfile "$S/suricata.pid"
}
up_suricata()   { grep -q 'Engine started' "$S/log/suricata.log"; }
test_suricata() {
  on sensor suricata -T -c "$S/suricata.yaml" -l "$S/test" > "$S/said" 2>&1 || { grep '^E: ' "$S/said" | head -n 6; return 1; }
}
launch_badserver() { become isp1 python3 "$S/outside.py"; }
up_badserver()     { [ -n "$(on isp1 ss -Hltn sport = :8443)" ]; }
test_badserver()   { :; }

# copy MACHINE PORT TO [one-way]: send a copy of what PORT hears and says to TO.
copy() {
  ip netns exec "$1" tc qdisc del dev "$2" clsact 2> /dev/null || true
  ip netns exec "$1" tc qdisc add dev "$2" clsact
  ip netns exec "$1" tc filter add dev "$2" ingress matchall action mirred egress mirror dev "$3"
  [ "${4:-}" = one-way ] || ip netns exec "$1" tc filter add dev "$2" egress matchall action mirred egress mirror dev "$3"
}

sensor_settings() {
  cat > "$S/suricata.yaml" <<C
%YAML 1.1
---
# The sensor. On a server of your own this is /etc/suricata/suricata.yaml, and
# it is much longer. This is the part that you will change.
vars:
  address-groups:
    HOME_NET: "[192.168.0.0/16, 192.0.2.0/24, 203.0.113.0/29, 2001:db8::/32]"
    EXTERNAL_NET: "!\$HOME_NET"

# Two cards. Each hears a copy of what goes by at one place.
af-packet:
  - interface: office
    cluster-id: 98
    threads: 1
    tpacket-v3: yes
    ring-size: 2048
  - interface: shop
    cluster-id: 99
    threads: 1
    tpacket-v3: yes
    ring-size: 2048

default-rule-path: $S
rule-files:
  - harbor.rules
threshold-file: $S/threshold.config
classification-file: /etc/suricata/classification.config
reference-config-file: /etc/suricata/reference.config

# What it writes down. One line for each thing, in log/eve.json.
stats:
  enabled: yes
  interval: 5
outputs:
  - eve-log:
      enabled: yes
      filetype: regular
      filename: eve.json
      types:
        - alert:
            payload-printable: yes
        - http:
            extended: yes
        - dns
        - tls:
            extended: yes
        - ssh
        - files
        - flow
        - stats
logging:
  default-log-level: notice
  outputs:
    - console:
        enabled: yes
    - file:
        enabled: yes
        level: info
        filename: suricata.log

app-layer:
  protocols:
    http: { enabled: yes, libhtp: { default-config: { personality: IDS, request-body-limit: 100kb, response-body-limit: 100kb } } }
    dns: { udp: { enabled: yes, detection-ports: { dp: 53 } }, tcp: { enabled: yes, detection-ports: { dp: 53 } } }
    tls: { enabled: yes, detection-ports: { dp: 443 } }
    ssh: { enabled: yes }
C
  cat > "$S/harbor.rules" <<'C'
# The rules of this company. One rule is one line.
alert http any any -> any any (msg:"TEST the test word goes by"; http.uri; content:"/sensor-test"; sid:1000001; rev:1;)
alert http $EXTERNAL_NET any -> $HOME_NET any (msg:"Somebody asks for a file with secrets"; flow:established,to_server; http.uri; content:"/.env"; endswith; sid:1000002; rev:1;)
alert http any any -> $HOME_NET any (msg:"Words of a database language in an address"; flow:established,to_server; http.uri; content:"union"; nocase; content:"select"; nocase; distance:0; sid:1000003; rev:1;)
alert http $EXTERNAL_NET any -> $HOME_NET any (msg:"A Windows program is being fetched"; flow:established,to_client; file.data; content:"MZ"; startswith; sid:1000004; rev:1;)
alert tcp $HOME_NET any -> $HOME_NET any (msg:"One machine knocks at many ports"; flags:S; threshold:type both, track by_src, count 30, seconds 20; sid:1000005; rev:1;)
C
  cat > "$S/threshold.config" <<'C'
# What shall be quiet? One line for each decision, with a reason and a date.
C
}

sensor_files() {
  mkdir -p "$S/log" "$S/test" "$RUN/www/old"
  sensor_settings
  # Forgotten in the folder of the web server, as it happens. It opens nothing.
  printf '# the old shop\nDB_HOST=db.harbor.internal\nDB_PASSWORD=not-a-real-password\n' > "$RUN/www/old/.env"
  # What stands outside: a server with two "programs" and an open port. The
  # programs are text that begins with the two letters of every Windows program.
  cat > "$S/outside.py" <<'PY'
import http.server, socketserver, threading

PROGRAM = b"MZ" + b" This is a harmless text of the practice lab. It is no program." * 40


class Files(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "application/octet-stream")
        self.send_header("Content-Length", str(len(PROGRAM)))
        self.end_headers()
        self.wfile.write(PROGRAM)

    def log_message(self, *words):
        pass


class Hello(socketserver.BaseRequestHandler):
    def handle(self):
        self.request.recv(200)
        self.request.sendall(b"nothing to do\n")


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = daemon_threads = True


for address in "198.51.100.85", "198.51.100.90":
    threading.Thread(target=Server((address, 80), Files).serve_forever, daemon=True).start()
Server(("198.51.100.90", 8443), Hello).serve_forever()
PY
  sed "s|@RUN@|$RUN|g" > "$RUN/bin/sensor-day" <<'P'
#!/bin/bash
# sensor-day: what goes by on one ordinary day, in half a minute. Everything in
# here is harmless. Most of it only looks bad.
on() { ip netns exec "$@"; }
ask() { on "$1" curl -s -m 4 -o /dev/null "${@:2}"; }
export CURL_CA_BUNDLE=@RUN@/tls/ca.crt
ask laptop https://www.harbor.example/
ask isp1 --interface 198.51.100.77 -A "Mozilla/5.0 zgrab/0.x" http://192.0.2.80/.env
ask isp1 --interface 198.51.100.80 "http://192.0.2.80/?q=union+jack+flag,+select+size"; sleep 1
ask desk http://www.harbor.example/
ask isp1 --interface 198.51.100.77 -A "Mozilla/5.0 zgrab/0.x" http://192.0.2.80/shop/.env; sleep 1
ask laptop --resolve software.harbor.example:80:198.51.100.85 -A "HarborUpdater/2.1" http://software.harbor.example/printer-driver-4.2.exe
ask isp1 --interface 198.51.100.77 -A "Mozilla/5.0 zgrab/0.x" http://192.0.2.80/backup/.env; sleep 1
on files python3 - <<'PY'
import socket
for port in range(20, 60):                          # the nightly list: which doors are open?
    s = socket.socket(); s.settimeout(0.3)
    s.connect_ex(("192.168.10.20", port)); s.close()
PY
ask desk -A "Mozilla/5.0 (Windows NT 10.0)" http://198.51.100.90/invoice_2026.exe; sleep 1
ask isp1 --interface 198.51.100.77 -A "Mozilla/5.0 zgrab/0.x" http://192.0.2.80/old/.env
for i in 1 2 3 4 5; do on desk bash -c 'exec 3<> /dev/tcp/198.51.100.90/8443; echo desk >&3; head -n 1 <&3' > /dev/null; sleep 3; done &
ask desk "http://www.harbor.example/edit?text=How+to+join+the+union+and+select+a+delegate"
ask laptop https://www.harbor.example/api/health
wait; sleep 8
P
  chmod +x "$RUN/bin/sensor-day"
}

extra_sensor() {
  local a
  for a in suricata jq; do command -v $a > /dev/null || die "the extra 'sensor' needs: apt install suricata jq"; done
  has suricata badserver
  machine sensor
  # Addresses for the strangers outside, on the provider's router.
  for a in 77 80 85 90; do ip -n isp1 address add 198.51.100.$a/32 dev lo; done
  ip -n isp2 route add 198.51.100.64/27 via 198.51.100.1
  cable sensor office - sw1 copy -
  cable sensor shop - sw3 copy -
  for a in sw1 sw3; do ip -n $a link set copy up; done
  # The two cards have no address. They only listen.
  for a in office shop; do
    on sensor sysctl -qw "net.ipv6.conf.$a.disable_ipv6=1"
    ip -n sensor link set $a up promisc on
  done
  copy sw1 gw copy; copy sw3 web copy
  sensor_files
  guard_service start badserver
  guard_service start suricata
  say "A machine 'sensor' listens at two places. Its card 'office' hears a copy of everything that"
  say "goes to and from the office router (port gw of sw1), its card 'shop' a copy of everything at"
  say "the web server (port web of sw3). Suricata reads both. Settings, rules and log: $S"
  say "Try: run laptop curl -s http://www.harbor.example/sensor-test, then look into log/eve.json"
}

# shellcheck disable=SC2034
FAULTS_sensor="one-way copy-gone wrong-home broken-rule too-quiet blind-filter"
fault_sensor() {
  copy sw1 gw copy; copy sw3 web copy
  sensor_settings
  case $1 in
    one-way)     copy sw3 web copy one-way ;;
    copy-gone)   on sw1 tc qdisc del dev gw clsact ;;
    wrong-home)  sed -i 's|HOME_NET: .*|HOME_NET: "[192.168.0.0/16, 192.0.2.0/24, 203.0.113.0/29]"|' "$S/suricata.yaml" ;;
    broken-rule) sed -i '/1000002/s/content:"\/.env"; endswith;/content:"\/.env" endswith;/' "$S/harbor.rules" ;;
    too-quiet)   printf '# 2026-11-20 the nightly list of the file server is not an attack\nsuppress gen_id 1, sig_id 1000002\nsuppress gen_id 1, sig_id 1000005\n' >> "$S/threshold.config" ;;
    blind-filter) sed -i '/cluster-id: 99/s/$/\n    bpf-filter: "not tcp port 80"/' "$S/suricata.yaml" ;;
    *)           return 1 ;;
  esac
  guard_service restart suricata
}
explain_sensor() {
  case $1 in
    one-way)     say "The switch sw3 copies only what the web server says, and not what it is asked." ;;
    copy-gone)   say "The switch sw1 no longer sends a copy to the sensor. After a restart, nobody had set it again." ;;
    wrong-home)  say "HOME_NET has only the old addresses. Whatever goes over IPv6 is nobody's, and most rules never fit." ;;
    broken-rule) say "A semicolon is missing in rule 1000002, so the sensor runs without this rule." ;;
    too-quiet)   say "Somebody has silenced two rules completely, instead of one machine in one rule." ;;
    blind-filter) say "A filter in the settings of the card 'shop' leaves out port 80, probably to save work." ;;
  esac
}
# since SECONDS-AGO-MARK FILTER: is there such a line in the log since the mark?
seen() { tail -c "+$MARK" "$S/log/eve.json" | jq -e -s "any($1)" > /dev/null; }
check_sensor() {
  MARK=$(($(stat -c %s "$S/log/eve.json" 2> /dev/null || echo 0) + 1))
  on laptop curl -s -m 4 -o /dev/null http://www.harbor.example/sensor-test || true
  on isp1 curl -s -m 4 -o /dev/null --interface 198.51.100.77 http://192.0.2.80/check/.env || true
  on desk curl -s -m 4 -o /dev/null http://198.51.100.85/check.exe || true
  on desk curl -6 -s -m 4 -o /dev/null "http://www.harbor.example/?check=union+select" || true
  on files python3 -c 'import socket
for p in range(20, 60):
    s = socket.socket(); s.settimeout(0.3); s.connect_ex(("192.168.10.30", p)); s.close()' || true
  on laptop python3 -c 'import socket
for p in range(20, 60):
    s = socket.socket(); s.settimeout(0.3); s.connect_ex(("192.168.20.5", p)); s.close()' || true
  sleep 7
  works "the office card hears both directions of a conversation"  seen '.[]; .event_type == "http" and .in_iface == "office" and .http.status == 404 and .http.url == "/sensor-test"'
  works "the shop card, too"                                      seen '.[]; .event_type == "http" and .in_iface == "shop" and .http.status == 404 and .http.url == "/check/.env"'
  works "the test word raises an alarm in the office"             seen '.[]; .in_iface == "office" and .alert.signature_id == 1000001'
  works "a stranger who asks for secrets raises one at the shop"  seen '.[]; .in_iface == "shop" and .alert.signature_id == 1000002'
  works "our own IPv6 addresses count as ours"                    seen '.[]; .alert.signature_id == 1000003 and .dest_port == 80 and (.dest_ip | startswith("2001"))'
  works "a program that is fetched raises one"                    seen '.[]; .in_iface == "office" and .alert.signature_id == 1000004'
  works "the laptop at many doors raises one"                     seen '.[]; .alert.signature_id == 1000005 and .src_ip == "192.168.10.20"'
  works "no rule was left out at the start"                       all_rules
}
all_rules() { test_suricata && ! grep -q ', [1-9][0-9]* rules failed' "$S/said" && ! grep -q '^E: ' "$S/log/suricata.log"; }

# ---------------------------------------------------------------- the doors
# What netlab.sh calls.

guard_extra() { "extra_$1"; }
guard_break() { # SCENE [FAULT]
  local list="FAULTS_$1" f
  grep -qsx "$1" $RUN/extras || { extra "$1" > /dev/null; }
  f=${2:-$(printf '%s\n' ${!list} | shuf -n 1)}
  printf '%s\n' ${!list} | grep -qx "$f" || die "the scene '$1' has no fault called '$f'. It has: ${!list}"
  "fault_$1" "$f" || die "the fault could not be made"
  printf '%s %s\n' "$1" "$f" > $RUN/guard-fault
  if [ -n "${2:-}" ]; then "explain_$1" "$f"
  else say "Something in the scene '$1' is broken. When you think it is repaired: check $1. When you give up: reveal"; fi
}
guard_reveal() { local s f; read -r s f < $RUN/guard-fault; "explain_$s" "$f"; }
guard_check() {
  BAD=0
  grep -qsx "$1" $RUN/extras || die "build it first: extra $1"
  "check_$1"
  [ "$BAD" = 0 ] || { say "$BAD fail."; return 1; }
  if [ -e $RUN/guard-fault ] && [ "$(cut -d' ' -f1 $RUN/guard-fault)" = "$1" ]; then
    say "Everything works, so the fault is repaired. It was:"; guard_reveal; rm -f $RUN/guard-fault
  else say "Everything works."; fi
}
