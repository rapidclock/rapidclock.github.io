// Take a shell command apart and say what each piece does, using a tool's own
// option list (_data/nettools/<tool>.yml). Pure functions: the page uses them
// in the browser, and scripts/check_tools.py runs them in Node so that every
// command printed in a reference can be explained.

/** Split a command into words, keeping quoted parts together. */
export function tokenise(cmd) {
  const out = [];
  let cur = "";
  let quote = null;
  const input = String(cmd);
  const flush = () => {
    if (cur) out.push(cur);
    cur = "";
  };
  for (let i = 0; i < input.length; i++) {
    const c = input[i];
    if (c === "\\" && quote !== "'" && i + 1 < input.length) {
      const next = input[++i];
      if (next !== "\n") cur += c + next;
    } else if (quote) {
      cur += c;
      if (c === quote) quote = null;
    } else if (c === "'" || c === '"') {
      quote = c;
      cur += c;
    } else if (/\s/.test(c)) {
      flush();
      // A pasted code block can contain multiple commands.
      if (c === "\n" && out.length && !SEPARATORS.includes(out.at(-1))) out.push("\n");
    } else if ("|&;<>".includes(c) || (/[12]/.test(c) && !cur && input[i + 1] === ">")) {
      const op = OPERATORS.find((key) => input.startsWith(key, i));
      if (!op) {
        cur += c;
        continue;
      }
      flush();
      out.push(op);
      i += op.length - 1;
    } else cur += c;
  }
  flush();
  if (out.at(-1) === "\n") out.pop();
  return out;
}

const bare = (s) => s.replace(/^(['"])(.*)\1$/s, "$2");

const HELPERS = {
  sudo: "Run what follows as the administrator (root).",
  grep: "Keep only the lines that match a pattern.",
  sort: "Sort the lines.",
  uniq: "Merge repeated lines.",
  head: "Keep only the first lines.",
  tail: "Keep only the last lines.",
  wc: "Count lines, words or characters.",
  awk: "Pick out columns from each line.",
  sed: "Edit the text as it goes past.",
  cut: "Pick out columns from each line.",
  less: "Show the output one screen at a time.",
  watch: "Run the command again and again and show the latest output.",
  timeout: "Stop the command after this many seconds.",
  echo: "Print this text. In front of a `|` it becomes the next command's input.",
  printf: "Print this text. In front of a `|` it becomes the next command's input.",
  tee: "Show the output and save a copy to a file.",
  xargs: "Turn the lines it receives into arguments for another command.",
  time: "Report how long the command took.",
  cat: "Print a file.",
  ssh: "Run what follows on another machine.",
};

const JOINERS = { "\n": "Start a new command.", "|": "Send the output of the command on the left into the one on the right.", "&&": "Run the next command only if this one worked.", "||": "Run the next command only if this one failed.", ";": "Wait for this command to finish, then run the next one even if the first failed.", "&": "Run it in the background.", ">": "Write the output to a file.", ">>": "Add the output to the end of a file.", "<": "Read the input from a file.", "2>&1": "Send error messages to the same place as normal output.", "2>": "Write standard error to a file.", "2>>": "Append standard error to a file.", "1>": "Write standard output to a file.", "1>>": "Append standard output to a file." };

const SEPARATORS = ["|", "&&", "||", ";", "&", "\n"];
const OPERATORS = Object.keys(JOINERS).sort((a, b) => b.length - a.length);
const applies = (entry, os, command) =>
  (!entry.only || entry.only === os) && (!entry.commands || entry.commands.includes(command));

function meaning(o, os, value) {
  const key = value && bare(value);
  const detail = o.values && Object.hasOwn(o.values, key) ? o.values[key] : "";
  return [o.does, o[os], detail].filter(Boolean).join(" ");
}

/** Options that exist on this system, by every spelling. */
function index(tool, os, command) {
  const map = new Map();
  for (const o of tool.options || []) {
    if (!applies(o, os, command)) continue;
    const names = [o.flag, o.long].filter(Boolean).flatMap((s) => String(s).split(/,\s*/));
    for (const n of names) if (!map.has(n)) map.set(n, o);
  }
  return map;
}

// Several lessons cover the same executable. Dispatch each command on its
// own, including commands after a pipe, a wrapper or a line break.
export function resolveTool(tokens, i, tools) {
  const name = tokens[i];
  const next = tokens[i + 1];
  const preferred = {
    ifconfig: "ip",
    networksetup: next === "-listallhardwareports" ? "ethtool" : "nmcli",
    resolvectl: "nslookup",
    scutil: "dscacheutil",
  };
  if (name === "ip" && tokens[i + (/^-[46]$/.test(next) ? 2 : 1)] === "neigh") {
    preferred.ip = "arp";
  }
  return tools.find(t => t.name === preferred[name] && t.aliases?.includes(name))
    || tools.find(t => t.name === name)
    || tools.find(t => t.aliases?.includes(name));
}

/**
 * Explain a command. Returns [{ text, note, kind, id }] where kind is tool,
 * option, value, word, arg, helper, join or unknown.
 */
export function explain(cmd, tool, os = "linux", available = []) {
  let opts, command, current, words;
  const candidates = [tool, ...available];
  const out = [];
  const toks = tokenise(cmd);
  let mode = "start"; // start: a command name comes next. tool: inside ours. other: someone else's
  let args = 0;
  for (let i = 0; i < toks.length; i++) {
    const t = toks[i];
    if (Object.hasOwn(JOINERS, t)) {
      out.push({ text: t === "\n" ? "↵" : t, note: JOINERS[t], kind: "join" });
      if (SEPARATORS.includes(t)) mode = "start";
      else if (/^([12]?>>?|<)$/.test(t) && toks[i + 1] && !Object.hasOwn(JOINERS, toks[i + 1])) {
        const file = toks[++i];
        const nothing = t === "<" ? "An empty file. So the command gets no input, and does not wait for you to type." : "Discard this stream.";
        out.push({ text: file, note: bare(file) === "/dev/null" ? nothing : "The file.", kind: "value" });
      }
      continue;
    }
    if (mode === "start") {
      const selected = resolveTool(toks, i, candidates);
      if (selected) {
        mode = "tool";
        command = t;
        opts = index(selected, os, command);
        args = 0;
        words = (selected.words || []).filter((w) => applies(w, os, command)).map((w) => ({
          ...w, re: new RegExp(`^(?:${w.match})$`, command === "dig" ? "i" : ""),
        }));
        current = selected;
        out.push({ text: t, note: (command === current.name && current.short) || current.alias_notes?.[command] || `The ${command} command.`, kind: "tool" });
      } else if (t === "sudo" || t === "time") out.push({ text: t, note: HELPERS[t], kind: "helper" });
      else if (/^[A-Z_]+=/.test(t)) out.push({ text: t, note: "Set an environment variable for this one command.", kind: "helper" });
      else {
        const known = Object.hasOwn(HELPERS, t);
        // watch and timeout run another command, so keep looking for ours.
        if (t === "watch" || t === "timeout") {
          out.push({ text: t, note: HELPERS[t], kind: "helper" });
          while (toks[i + 1] && !Object.hasOwn(JOINERS, toks[i + 1])
              && !resolveTool(toks, i + 1, candidates) && toks[i + 1] !== "sudo") out.push({ text: toks[++i], note: "Setting for " + t + ".", kind: "value" });
          continue;
        }
        out.push({ text: t, note: known ? HELPERS[t] : `Another command, ${t}.`, kind: known ? "helper" : "unknown" });
        mode = "other";
      }
      continue;
    }
    if (mode === "other") {
      const prev = out[out.length - 1];
      prev.text += ` ${t}`;
      continue;
    }
    // Inside our tool.
    const next = Object.hasOwn(JOINERS, toks[i + 1]) ? undefined : toks[i + 1];
    const direct = opts.get(t);
    if (direct) {
      const count = direct.arg && !direct.optional ? (direct.arity || 1) : 0;
      const needsEquals = count && t.startsWith("+");
      const values = [];
      while (!needsEquals && values.length < count && i + 1 < toks.length && !Object.hasOwn(JOINERS, toks[i + 1])) {
        values.push(toks[++i]);
      }
      const missing = values.length < count;
      const syntax = t + (needsEquals ? "=" : " ") + direct.arg;
      const hint = missing ? `Expected \`${syntax}\`. ` : "";
      out.push({
        text: [t, ...values].join(" "),
        note: hint + meaning(direct, os, values[0]),
        kind: missing ? "unknown" : "option",
        id: direct.flag,
      });
      continue;
    }
    if (/^[-+]./.test(t)) {
      const eq = t.match(/^(--?[\w-]+|\+\w+)=(.*)$/s);
      if (eq && opts.get(eq[1])?.arg && !opts.get(eq[1]).arity && (eq[2] || !t.startsWith("+"))) {
        const o = opts.get(eq[1]);
        out.push({ text: t, note: meaning(o, os, eq[2]), kind: "option", id: o.flag });
        continue;
      }
      const glued = cluster(t, opts, next);
      if (glued) {
        for (const g of glued.parts) {
          const missing = g.o.arg && !g.o.optional && g.text === g.o.flag;
          const note = missing ? `Expected ${g.o.arg}. ${meaning(g.o, os)}` : meaning(g.o, os, g.value);
          out.push({ text: g.text, note, kind: missing ? "unknown" : "option", id: g.o.flag });
        }
        if (glued.next) i++;
        continue;
      }
    }
    const w = words.find((x) => x.re.test(bare(t)));
    if (w) {
      const takes = w.arg && toks[i + 1] != null && !Object.hasOwn(JOINERS, toks[i + 1]);
      out.push({ text: takes ? `${t} ${toks[++i]}` : t, note: meaning(w, os), kind: "word" });
      continue;
    }
    if (/^-./.test(t) || (command === "dig" && t.startsWith("+"))) {
      // It may belong to the version on the other system: say so, and what it does there.
      const there = os === "linux" ? "macos" : "linux";
      const theirs = index(current, there, command);
      const o = theirs.get(t);
      const takes = o?.arg && !o.optional && toks[i + 1] != null && !Object.hasOwn(JOINERS, toks[i + 1]);
      const found = o ? { parts: [{ text: takes ? `${t} ${toks[i + 1]}` : t, o }], next: takes } : cluster(t, theirs, next);
      if (!found) out.push({ text: t, note: "Not in this reference. Check the manual.", kind: "unknown" });
      else {
        const platform = there === "linux" ? "Linux" : "macOS and BSD";
        if (found.parts.length > 1) {
          // Do not consume an argument or assign shared letters the other
          // platform's meanings when the group is invalid on this system.
          const tip = command === "netstat" && os === "macos"
            ? " Here -l expands IPv6 addresses on macOS and -p needs a protocol. Try `netstat -an -p tcp` and look for LISTEN."
            : "";
          out.push({ text: t, note: "This group matches the " + platform + " reference. Check each flag on the selected system." + tip, kind: "unknown" });
        } else {
          const g = found.parts[0];
          out.push({ text: g.text, note: `**${platform} only.** ${meaning(g.o, there)}`, kind: "unknown" });
          if (found.next) i++;
        }
      }
      continue;
    }
    const a = current.args || [];
    const note = a[Math.min(args, a.length - 1)];
    args++;
    out.push({ text: t, note: note || "An argument.", kind: note ? "arg" : "unknown" });
  }
  return out;
}

/** -nni eth0, -c5: several one-letter options in one word. */
function cluster(t, opts, next) {
  if (!/^-[A-Za-z0-9]/.test(t)) return null;
  const parts = [];
  for (let k = 1; k < t.length; k++) {
    const o = opts.get(`-${t[k]}`);
    if (!o || o.arity > 1) return null;
    if (o.arg && (!o.optional || k + 1 < t.length)) {
      const rest = t.slice(k + 1);
      if (rest) parts.push({ text: `-${t[k]}${rest}`, o, value: rest });
      else if (next != null) return parts.push({ text: `-${t[k]} ${next}`, o, value: next }), { parts, next: true };
      else parts.push({ text: `-${t[k]}`, o });
      return { parts, next: false };
    }
    // -nn, -vvv: a letter repeated on purpose is its own entry when documented.
    let run = 1;
    while (t[k + run] === t[k]) run++;
    const multi = run > 1 && opts.get(`-${t[k].repeat(run)}`);
    if (multi) {
      parts.push({ text: `-${t[k].repeat(run)}`, o: multi });
      k += run - 1;
    } else parts.push({ text: `-${t[k]}`, o });
  }
  return { parts, next: false };
}
