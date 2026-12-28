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
#
# Everything in here defends or tests. Where a lesson needs something to go
# wrong, the lab breaks its own settings, or sends harmless nonsense.

# shellcheck disable=SC2034
GUARD_EXTRAS="signed"
# shellcheck disable=SC2034
GUARD_SERVICES="resolver"

# ---------------------------------------------------------------- programs

# Every server program of a scene is started by a function launch_NAME, which
# ends in "become". Its process ID and its log are in $RUN/guard.
become() { # MACHINE COMMAND...: turn into this program, on this machine
  local ns=$1 free=(); shift
  ! aa-enabled -q 2>/dev/null || free=(aa-exec -p unconfined --)
  exec ip netns exec "$ns" "${free[@]}" setsid "$@"
}
guard_service() {
  local what=$1 name=$2 pid=$RUN/guard/$2.pid tries=0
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
      kill -HUP "$(cat "$pid")" 2>/dev/null || die "$name is not running" ;;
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
  : > $G/clock; filter_list      # a fault that was repaired before leaves no traces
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
