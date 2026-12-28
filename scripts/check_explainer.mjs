// Called by check_tools.py with the same reference data Jekyll uses.
import assert from "node:assert/strict";
import { explain, tokenise } from "../assets/js/explain-core.js";

let text = "";
for await (const chunk of process.stdin) text += chunk;
const jobs = JSON.parse(text);
const results = [];
for (const { tool, cmds, companions } of jobs) {
  for (const [cmd, os] of cmds) {
    const unknown = explain(cmd, tool, os, companions).filter((p) => p.kind === "unknown");
    results.push([tool.name, cmd, os, unknown.map((p) => p.text)]);
  }
}

// A successful lookup can still take the wrong argument or explain another
// program's flag. Check both the grouping and the meaning of typed examples.
for (const { tool, companions } of jobs) {
  const parse = (cmd, os) => explain(cmd, tool, os, companions);
  const pieces = (cmd, os) => parse(cmd, os).map((p) => p.text);
  const meanings = (cmd, os) => parse(cmd, os).map((p) => p.note);
  if (["dscacheutil", "nslookup", "dig"].includes(tool.name)) {
    const line = "sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder";
    for (const os of ["linux", "macos"]) {
      const parts = parse(line, os);
      assert.deepEqual(parts.map((p) => p.text),
        ["sudo", "dscacheutil", "-flushcache", ";", "sudo", "killall", "-HUP", "mDNSResponder"]);
      assert.deepEqual(parts.map((p) => p.kind),
        ["helper", "tool", "option", "join", "helper", "tool", "option", "word"]);
      assert.match(parts[2].note, /Directory Service cache/);
      assert.match(parts[3].note, /even if/);
      assert.match(parts[5].note, /signal/);
      assert.match(parts[6].note, /SIGHUP/);
      assert.match(parse(line.replace("; ", "&&"), os)[3].note, /only if/);
    }
    assert.deepEqual(pieces("dscacheutil -q host -a name localhost"),
      ["dscacheutil", "-q host", "-a name localhost"]);
    assert.match(meanings("dscacheutil -q host -a ip_address ::1").at(-1), /IPv6/);
    assert.equal(parse("dscacheutil -q host -a name; scutil --dns")[2].kind, "unknown");
    assert.equal(parse("dscacheutil -HUP")[1].kind, "unknown");
    assert.equal(parse("killall -flushcache")[1].kind, "unknown");
  }
  if (tool.name === "nslookup") {
    assert.deepEqual(pieces("host -a example.test", "macos"), ["host", "-a", "example.test"]);
  }
  if (tool.name === "netstat") {
    const mixed = parse("netstat -tulnp", "macos").at(-1);
    assert.equal(mixed.kind, "unknown");
    assert.match(mixed.note, /-p needs a protocol/);
    assert.doesNotMatch(mixed.note, /PID/);
    assert.match(meanings("netstat -u", "macos")[1], /Unix domain/);
    assert.deepEqual(pieces("sudo netstat -tulnp"), ["sudo", "netstat", "-t", "-u", "-l", "-n", "-p"]);
    assert.match(meanings("netstat -anp").at(-1), /PID/);
    assert.equal(parse("netstat -anp", "macos").at(-1).kind, "unknown");
    assert.deepEqual(pieces("netstat -anp tcp", "macos"), ["netstat", "-a", "-n", "-p tcp"]);
    assert.match(meanings("netstat -l", "macos")[1], /IPv6/);
    assert.match(meanings("netstat -l", "linux")[1], /listeners/);
    assert.match(meanings("netstat -w", "linux")[1], /raw sockets/);
    assert.deepEqual(pieces("netstat -I en0 -w 2", "macos"), ["netstat", "-I en0", "-w 2"]);
    assert.match(meanings("netstat -rn -f inet6", "macos").at(-1), /IPv6/);
    assert.match(meanings("netstat -A inet6")[1], /family/);
    assert.match(meanings("netstat -A", "macos")[1], /control block/);
    assert.match(meanings("netstat -ant 2").at(-1), /seconds/);
    assert.match(meanings("netstat --programs")[1], /PID/);
  }
  if (tool.name === "ss" || tool.name === "ip") {
    assert.match(meanings("netstat -an -p tcp", "macos").at(-1), /protocol/);
    assert.match(meanings("netstat -rn -f inet6", "macos").at(-1), /IPv6/);
    assert.match(meanings("netstat -p", "linux")[1], /PID/);
  }
  if (tool.name === "ss") {
    assert.match(meanings("ss -p")[1], /program/);
    for (const os of ["linux", "macos"]) {
      const cmd = "lsof -nP -a -p 1234 -iTCP";
      assert.deepEqual(pieces(cmd, os), ["lsof", "-nP", "-a", "-p 1234", "-iTCP"]);
      assert.match(meanings(cmd, os)[2], /intersect/i);
      assert.match(meanings(cmd, os)[3], /process number/);
    }
    assert.match(meanings("ss -m && nettop -m tcp", "macos").at(-1), /kind/);
    assert.match(meanings("ss -m", "macos")[1], /Linux only/);
    assert.match(meanings("ss -tn '( sport = :80 or dport = :80 )'").at(-1), /peer/);
  }
  if (tool.name === "tshark") {
    assert.match(meanings("tshark -B 4")[1], /buffer/);
    assert.match(meanings("editcap -B '2026-01-01 01:00:00' a.pcap b.pcap")[1], /before/);
    assert.deepEqual(pieces("capinfos -c -a -e session.pcap"), ["capinfos", "-c", "-a", "-e", "session.pcap"]);
    assert.match(meanings("tshark -e dns.id")[1], /Transaction ID/);
    assert.match(meanings("tshark -edns.response_to")[1], /original query/);
    assert.match(meanings("tshark -E header=y")[1], /heading row/);
    const filter = "'dns.flags.response == 1 && dns.flags.rcode != 0'";
    assert.deepEqual(pieces("tshark -2 -nr f -Y " + filter + " -T fields -E header=y -e dns.id"),
      ["tshark", "-2", "-n", "-r f", "-Y " + filter, "-T fields", "-E header=y", "-e dns.id"]);
  }
  if (tool.name === "curl") {
    for (const redirect of ["2>errors.log", "2> errors.log", "2>>errors.log", "2>/dev/null.txt"]) {
      const parts = parse("curl https://example.test/2 " + redirect);
      assert.deepEqual(parts.map(p => p.kind), ["tool", "arg", "join", "value"]);
      assert.match(parts[2].note, /standard error/);
      assert.doesNotMatch(parts[3].note, /Discard/);
    }
    assert.match(meanings("curl example.test 2>/dev/null").at(-1), /Discard/);
    assert.deepEqual(pieces("curl '2>out' 2>&1"), ["curl", "'2>out'", "2>&1"]);
    const header = '"If-None-Match: \\"old label\\""';
    assert.deepEqual(pieces("curl -fsS --max-time 4 \\\n  -H " + header + " -D - 'https://example.test/?a=1&b=2'"),
      ["curl", "-f", "-s", "-S", "--max-time 4", "-H " + header, "-D -", "'https://example.test/?a=1&b=2'"]);
    assert.equal(parse("curl --etag-save").at(-1).kind, "unknown");
    assert.equal(parse("curl --fail-with-body").at(-1).id, "--fail-with-body");
  }
  if (tool.name === "dig") {
    const dns = parse("dig @192.0.2.53 www.harbor.example. AAAA +time=2 +bufsize=1232 +ignore");
    assert.deepEqual(dns.slice(4).map((p) => p.id), ["+time", "+bufsize", "+ignore"]);
    assert.equal(dns[3].kind, "word");
    assert.equal(parse("dig example.test aaaa")[2].kind, "word");
    assert.equal(parse("dig +typo").at(-1).kind, "unknown");
    assert.equal(parse("dig +time example.test")[1].kind, "unknown");
  }
  if (tool.name === "tcpdump") {
    assert.deepEqual(pieces("tcpdump -nnvvvr f 'udp dst port 53'|wc -l"),
      ["tcpdump", "-nn", "-vvv", "-r f", "'udp dst port 53'", "|", "wc -l"]);
    assert.equal(parse("tcpdump -nnr | wc")[2].kind, "unknown");
    assert.deepEqual(tokenise("tcpdump -r file\\ name 'tcp[tcpflags] & 2 != 0'"),
      ["tcpdump", "-r", "file\\ name", "'tcp[tcpflags] & 2 != 0'"]);
  }
}
const tools = jobs.map((job) => job.tool);
const dig = tools.find((t) => t.name === "dig");
if (dig && tools.some((t) => t.name === "curl")) {
  const line = "dig example.test A\ncurl -sS https://example.test/";
  assert.deepEqual(explain(line, dig, "linux", tools).map((p) => p.kind),
    ["tool", "arg", "word", "join", "tool", "option", "option", "arg"]);
}
// Replay commands with all definitions loaded, just like All Commands.
for (const { tool, cmds } of jobs) {
  for (const [cmd, os] of cmds) {
    const parts = explain(cmd, tool, os, tools);
    assert.deepEqual(parts.filter(p => p.kind === "unknown"), [], cmd);
  }
}
const netstat = tools.find(t => t.name === "netstat");
if (netstat && tools.some(t => t.name === "ss")) {
  for (const wrapper of ["watch -n 1", "timeout 5"]) {
    const parts = explain("netstat -rn; " + wrapper + " ss -ltn\nnetstat -an", netstat, "linux", tools);
    assert.deepEqual(parts.filter(p => p.kind === "tool").map(p => p.text), ["netstat", "ss", "netstat"]);
    assert.match(parts.find(p => p.text === "-l").note, /wait/);
  }
}
console.log(JSON.stringify(results));
