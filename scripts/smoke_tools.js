// Run with Playwright and a built site served locally, like smoke_visuals.js.
// SITE_URL=http://localhost:4000 node scripts/smoke_tools.js
const assert = require("node:assert/strict");
const { chromium } = require("playwright");
const site = process.env.SITE_URL || "http://localhost:4000";
const refresh = "sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder";
const examples = {
  dscacheutil: [
    ["linux", refresh, /SIGHUP/],
    ["macos", "dscacheutil -q host -a name localhost", /hostname/],
    ["macos", "dig @192.0.2.53 web.harbor.example AAAA", /IPv6/],
    ["macos", refresh, /Directory Service cache/],
    ["macos", refresh.replace(";", " &&"), /only if/],
  ],
  nslookup: [
    ["linux", "host -a example.test", /long form/],
    ["macos", refresh, /SIGHUP/],
  ],
  netstat: [
    ["linux", "sudo netstat -tulnp", /PID/],
    ["linux", "netstat -w", /raw sockets/],
    ["linux", "netstat --tcp --listening --numeric --programs", /PID/],
    ["macos", "netstat -I en0 -w 2", /interval/],
    ["macos", "netstat -rn -f inet6", /IPv6/],
    ["macos", "netstat -anp tcp", /protocol/],
  ],
  ip: [
    ["linux", "netstat -anp", /PID/],
    ["macos", "netstat -rn -f inet6", /IPv6/],
  ],
  ss: [
    ["linux", "ss -tnp state established '( sport = :8765 or dport = :8765 )'", /peer/],
    ["linux", "lsof -nP -a -p 1234 -iTCP", /process number/],
    ["macos", "netstat -an -p tcp | grep TIME_WAIT", /protocol/],
    ["macos", "lsof -nP -a -p 1234 -iTCP", /Intersect/],
  ],
  wireshark: [
    ["linux", "tshark -2 -nr session.pcap -Y 'dns.flags.response == 1 && dns.flags.rcode != 0' -T fields -E header=y -e dns.flags.rcode", /NXDOMAIN/],
    ["linux", "capinfos -c -a -e session.pcap", /earliest/],
    ["linux", "tshark -B 4 -c 100 -i eth0", /buffer/],
    ["macos", "editcap -B '2026-01-01 14:05:00' trace.pcap piece.pcap", /before/],
  ],
  dig: [
    ["linux", "dig @192.0.2.53 web.harbor.example. AAAA +bufsize=1232 +ignore +time=2 +tries=1", /EDNS/],
    ["macos", "dig +dnssec +qr web.harbor.example", /DO bit/],
  ],
  tcpdump: [
    ["linux", "tcpdump -nnvvvr session.pcap 'host 192.0.2.80 and (tcp port 80 or tcp port 81)'|wc -l", /Parentheses/],
    ["macos", "sudo tcpdump -n -k NP -i pktap,en0", /program/],
  ],
  curl: [
    ["linux", "curl -fsS --max-time 5 \\\n  -H 'If-None-Match: \"old label\"' -D - 'http://127.0.0.1:8765/berths?a=b&x=y'", /header/],
    ["macos", "curl --fail-with-body --etag-save berths.tag http://127.0.0.1:8765/berths", /22/],
  ],
};
const filters = { dscacheutil: "-flushcache", nslookup: "-type", netstat: "-p", ip: "-n", curl: "--etag-save", ss: "-N", wireshark: "-E", tcpdump: "-B", dig: "+ignore", reference: "--etag-save" };

// Exercise both OS variants, even when one row is hidden.
function checkButtons() {
  const rows = [...document.querySelectorAll(".task-open")];
  const failures = [];
  for (const row of rows) {
    row.click();
    const details = row.closest(".task-cmd").nextElementSibling;
    if (!details?.querySelector(".piece") || details.querySelector(".is-unknown")) failures.push(row.textContent);
    row.click();
  }
  return { count: rows.length, failures };
}

// Compare the real text input with every expandable example on its own OS.
function checkPastes() {
  const input = document.querySelector("#explain-input");
  const output = document.querySelector("#explain-output");
  const failures = [];
  let count = 0;
  for (const os of ["linux", "macos"]) {
    document.querySelector('[data-os-btn="' + os + '"]').click();
    for (const button of document.querySelectorAll('.task-cmd[data-os="' + os + '"] .task-open')) {
      const cmd = button.querySelector("code").textContent;
      button.click();
      const expected = button.closest(".task-cmd").nextElementSibling.textContent;
      button.click();
      input.value = cmd;
      input.dispatchEvent(new Event("input"));
      count++;
      if (output.textContent !== expected || !output.querySelector(".is-tool") || output.querySelector(".is-unknown")) {
        failures.push([os, cmd]);
      }
    }
  }
  return { count, failures };
}

async function checkPage(page, id) {
  const all = id === "reference";
  const tests = all ? Object.values(examples).flat() : examples[id];
  const input = page.locator("#explain-input");
  const output = page.locator("#explain-output");
  const macOnly = id === "dscacheutil";
  const switchOs = (os) => macOnly ? undefined : page.locator('[data-os-btn="' + os + '"]').first().click();
  await page.goto(site + "/networking/tools/" + id + "/" + (all ? "" : "#reference"));
  await input.waitFor();
  for (const [os, line, expected] of tests) {
    await switchOs(os);
    await input.fill(line);
    assert.match(await output.innerText(), expected, line);
    if (line === refresh) {
      assert.deepEqual(await output.locator("dt").allTextContents(),
        ["sudo", "dscacheutil", "-flushcache", ";", "sudo", "killall", "-HUP", "mDNSResponder"]);
      assert.match(await output.locator(".is-join").innerText(), /even if/);
    }
    assert.equal(await output.locator(".is-unknown").count(), 0, line);
  }

  if (all || id === "netstat") {
    await input.fill("netstat -anp");
    assert.match(await output.locator(".is-unknown").innerText(), /protocol/);
    await switchOs("linux");
    assert.match(await output.innerText(), /PID/);
    assert.equal(await output.locator(".is-unknown").count(), 0);
    await switchOs("macos");
    if (all) {
      await input.fill("ss -s\nnetstat -s -p tcp");
      assert.match(await output.locator(".is-tool").last().innerText(), /kernel|routes/);
      assert.equal(await page.locator('#toc-list a[href="#netstat"]').innerText(), "netstat");
    }
  }
  const { count, failures } = await page.evaluate(checkButtons);
  assert(count > 0);
  assert.deepEqual(failures, []);
  if (all) assert.deepEqual(await page.evaluate(checkPastes), { count, failures: [] });
  const button = page.locator('.task-cmd[data-os="macos"] .task-open').first();
  await button.click();
  assert.equal(await button.getAttribute("aria-expanded"), "true");
  if (macOnly) await button.click();
  else await switchOs("linux");
  assert.equal(await button.getAttribute("aria-expanded"), "false");
  assert.equal(await page.locator(".is-inline").count(), 0);

  if (all) {
    await input.fill("dig example.test A\ncurl -sS https://example.test/");
    assert.equal(await output.locator(".is-tool").count(), 2);
  } else {
    const ids = await page.locator(".opt").evaluateAll((rows) => rows.map((r) => r.id));
    assert.equal(new Set(ids).size, ids.length, "Option anchors must be unique");
  }
  const filter = page.locator("#ref-filter");
  if (all) {
    assert.match(await page.locator(".doc-header .lede").innerText(), /clear the filter/i);
    await filter.fill("ping -w");
    const ping = page.locator('.task[data-tool="ping"]:visible .task-cmd:visible');
    assert(await ping.count() > 0);
    assert((await ping.allTextContents()).every(line => line.includes("-w")));
    await filter.fill("netstat -L");
    assert(await page.locator(".ref-empty").isVisible());
    await switchOs("macos");
    assert(await page.locator('.task[data-tool="netstat"]:visible').count() > 0);
    await switchOs("linux");
    await filter.fill("-flushcache");
    assert(await input.isHidden());
    const match = page.locator('.task[data-tool="dscacheutil"] .task-open').filter({ hasText: refresh });
    await match.click();
    const explanation = page.locator('.task[data-tool="dscacheutil"] .is-inline');
    assert(await explanation.isVisible());
    assert.match(await explanation.innerText(), /SIGHUP/);
    await filter.fill("");
    assert(await input.isVisible());
  }
  if (id === "netstat") {
    await switchOs("macos");
    await filter.fill("-L");
    assert.match(await page.locator(".opt:visible").first().innerText(), /listen queues/);
    await switchOs("linux");
    assert(await page.locator(".ref-empty").isVisible());
    assert.match(await page.locator(".ref-empty").innerText(), /Switch to macOS/);
    await filter.fill("-l");
    assert(await page.locator(".ref-empty").isHidden());
  }
  await filter.fill(filters[id]);
  assert(await page.locator(".tool-ref .task:visible, .tool-ref .opt:visible").count() > 0, filters[id]);
  await filter.fill("");

  await page.setViewportSize({ width: 380, height: 820 });
  await input.fill(tests[0][1]);
  assert(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), id + " overflow");
  await page.setViewportSize({ width: 1280, height: 900 });
  console.log(id, count, "inline commands and", tests.length, "typed examples passed");
}

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
  try {
    const page = await browser.newPage();
    const errors = [];
    page.on("pageerror", (error) => errors.push(error.message));
    for (const id of [...Object.keys(examples), "reference"]) await checkPage(page, id);
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
  }
})();
