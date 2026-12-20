---
title: AsyncSSH
description: Running commands and copying files on many servers at once from Python with AsyncSSH. Connections and host-key checking, exit statuses, timeouts, bounded concurrency across a fleet, and SFTP.
permalink: /languages/frameworks/python/asyncssh/
level: Intermediate
time: 25 min
prereqs:
  - /languages/general/async-io/
  - /languages/tcp-streams/
next:
  - /languages/frameworks/python/testing-mocking/
requires:
  python: [asyncssh]
---

## What it's for

When you look after more than a handful of servers, you end up writing scripts that log in to each one and run something: check a service, read disk usage, restart a process, copy a config file. Doing that with a loop of `ssh` subprocesses is slow (one host at a time) and awkward (parsing text, handling hangs). AsyncSSH is a full SSH client and server written for Python's `asyncio`, so one script can hold connections to hundreds of hosts at once on a single thread, with real exit codes, timeouts and SFTP file transfer built in.

It's the right tool when you're building your own automation: health checks, deploy steps, inventory collection, or a service that talks to network devices over SSH.

## The mental model

**A connection is a context manager.** `async with asyncssh.connect(host, username=..., client_keys=[...], known_hosts=...) as conn:` opens an encrypted, authenticated connection and closes it at the end of the block. One connection can run many commands and SFTP sessions.

**`conn.run()` runs a command and returns a result.** The result has `exit_status`, `stdout` and `stderr`. With `check=False`, a non-zero exit is just data you look at; with `check=True`, it raises `ProcessError`. `timeout=` bounds how long the command may take.

**Host keys prove you reached the right server.** The first thing SSH does is check the server's host key against your `known_hosts`. An unknown or changed key means you might be talking to an impostor, and the connection is refused. Turning the check off (`known_hosts=None`) removes that protection.

**Concurrency comes from `asyncio`.** Each host is a coroutine; `asyncio.gather` runs them together. Because SSH spends most of its time waiting on the network, one thread can drive many hosts. An `asyncio.Semaphore` limits how many run at once.

**SFTP is a client on the same connection.** `async with conn.start_sftp_client() as sftp:` gives you `put`, `get`, `listdir`, `open` and friends, over the connection you already authenticated.

## A complete example

So the program runs anywhere, it starts three small SSH servers inside the same process, each behaving like a different machine (one with nginx stopped, one nearly out of disk). The client half is exactly what you'd write against real servers: run a command on every host at most two at a time, report exit status and output, survive a hanging command, refuse an unknown host key, and upload a file over SFTP.

```python
import asyncio
import tempfile
from pathlib import Path

import asyncssh

# --- A tiny in-process SSH server so the example needs no real machines. ---

# Each "host" answers a few commands the way a real shell would.
def make_shell(nginx_active: bool, disk_use: int):
    async def handle_process(process: asyncssh.SSHServerProcess) -> None:
        cmd = process.command or ""
        if cmd == "sleep 10":
            await asyncio.sleep(10)
        elif cmd == "uptime":
            process.stdout.write("up 12 days, load average: 0.42\n")
        elif cmd == "df --output=pcent /":
            process.stdout.write(f"Use%\n {disk_use}%\n")
        elif cmd == "systemctl is-active nginx":
            process.stdout.write("active\n" if nginx_active else "inactive\n")
            process.exit(0 if nginx_active else 3)
            return
        else:
            process.stderr.write(f"{cmd}: command not found\n")
            process.exit(127)
            return
        process.exit(0)
    return handle_process


HOSTS = [make_shell(True, 41), make_shell(False, 63), make_shell(True, 97)]


class AcceptKey(asyncssh.SSHServer):
    def begin_auth(self, username: str) -> bool:
        return True  # require authentication (with the key below)


async def start_fake_hosts(n: int, client_key, root: Path):
    host_key = asyncssh.generate_private_key("ssh-ed25519")
    authorized = asyncssh.import_authorized_keys(client_key.export_public_key().decode())
    servers = []
    for shell in HOSTS[:n]:
        servers.append(await asyncssh.create_server(
            AcceptKey, "127.0.0.1", 0, server_host_keys=[host_key],
            authorized_client_keys=authorized, process_factory=shell,
            sftp_factory=lambda chan: asyncssh.SFTPServer(chan, chroot=str(root)),
        ))
    ports = [s.sockets[0].getsockname()[1] for s in servers]
    return servers, ports, host_key


# --- The client side: this is the code you'd write against real servers. ---
async def run_on_host(port, command, *, key, known_hosts, timeout=2.0):
    """Run one command on one host and report what happened, never raise."""
    try:
        async with asyncssh.connect("127.0.0.1", port, username="deploy",
                                    client_keys=[key], known_hosts=known_hosts,
                                    connect_timeout=5) as conn:
            result = await conn.run(command, check=False, timeout=timeout)
            return port, result.exit_status, (result.stdout or result.stderr).strip()
    except asyncssh.TimeoutError:
        return port, None, f"timed out after {timeout} s"
    except (OSError, asyncssh.Error) as exc:
        return port, None, f"connection failed: {exc}"


async def run_everywhere(ports, command, *, limit=2, **kw):
    sem = asyncio.Semaphore(limit)  # at most `limit` hosts at a time

    async def guarded(port):
        async with sem:
            return await run_on_host(port, command, **kw)

    return await asyncio.gather(*(guarded(p) for p in ports))


async def main() -> None:
    client_key = asyncssh.generate_private_key("ssh-ed25519")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        servers, ports, host_key = await start_fake_hosts(3, client_key, root)
        # Trust exactly this host key, as a known_hosts file would.
        known = asyncssh.import_known_hosts(
            f"127.0.0.1 {host_key.export_public_key().decode()}"
        )
        kw = {"key": client_key, "known_hosts": known}
        name = {p: f"host{i}" for i, p in enumerate(ports, 1)}

        for command in ["systemctl is-active nginx", "df --output=pcent /",
                        "reboot-now", "sleep 10"]:
            print(f"$ {command}")
            timeout = 0.5 if command == "sleep 10" else 2.0
            for port, status, text in await run_everywhere(ports, command, timeout=timeout, **kw):
                last_line = text.splitlines()[-1].strip() if text else ""
                print(f"  {name[port]}: exit={status} {last_line}")

        # A host whose key we don't know is refused before any command runs.
        _, status, text = await run_on_host(ports[0], "uptime", key=client_key,
                                            known_hosts=asyncssh.import_known_hosts(""))
        print("unknown host key:", text)

        # Upload a file over SFTP and read it back.
        local = root / "outbox.txt"
        local.write_text("release 1.4.2\n")
        async with asyncssh.connect("127.0.0.1", ports[0], username="deploy",
                                    client_keys=[client_key], known_hosts=known) as conn:
            async with conn.start_sftp_client() as sftp:
                await sftp.put(str(local), "/deployed.txt")
                async with sftp.open("/deployed.txt") as f:
                    print("sftp read back:", (await f.read()).strip())

        for s in servers:
            s.close()
            await s.wait_closed()


if __name__ == "__main__":
    asyncio.run(main())
# $ systemctl is-active nginx
#   host1: exit=0 active
#   host2: exit=3 inactive
#   host3: exit=0 active
# $ df --output=pcent /
#   host1: exit=0 41%
#   host2: exit=0 63%
#   host3: exit=0 97%
# $ reboot-now
#   host1: exit=127 reboot-now: command not found
#   host2: exit=127 reboot-now: command not found
#   host3: exit=127 reboot-now: command not found
# $ sleep 10
#   host1: exit=None timed out after 0.5 s
#   host2: exit=None timed out after 0.5 s
#   host3: exit=None timed out after 0.5 s
# unknown host key: connection failed: Host key is not trusted for host 127.0.0.1
# sftp read back: release 1.4.2
```

Look at how `run_on_host` treats failure. It never raises: every host comes back as `(port, status, text)`, whether the command worked, exited non-zero, hung or couldn't connect. In fleet automation that's essential. One unreachable host out of 200 shouldn't crash the run and hide the other 199 results; it should appear in the report as its own line.

The exit codes carry meaning the text doesn't. `systemctl is-active` prints "inactive" **and** exits 3; `127` is the shell's "command not found". Check `exit_status`, not just whether output looks right.

## Mistakes that bite

- **`known_hosts=None`.** It makes the connection "just work" and turns off the check that protects you from connecting to the wrong machine and handing it your credentials. Load your real `known_hosts` file, or collect and pin keys when hosts are created.
- **No timeouts.** A command that waits for input, or a host that accepts TCP and then stalls, holds your coroutine forever. Set `connect_timeout` on `connect` and `timeout` on `run`.
- **Unbounded concurrency.** `gather` over 2,000 hosts opens 2,000 connections at once, which can hit file-descriptor limits, overload a bastion host, or trip intrusion detection. Use a semaphore; 20 to 50 at a time is a typical start.
- **Building commands from strings.** `conn.run(f"grep {pattern} /var/log/app.log")` lets a pattern like `x; rm -rf /` run as a command. Quote arguments with `shlex.quote`, or avoid the shell and use SFTP for file work.
- **Treating stderr as failure.** Many tools print warnings to stderr and still succeed. The exit status is the authority.
- **One connection per command.** Connecting is the slow part (TCP, key exchange, authentication). Run several commands, or a script, over one connection.
- **Running destructive changes everywhere at once.** For restarts and deploys, go in batches (one host, then 10%, then the rest) and stop if the error rate climbs. The semaphore limits speed; it doesn't limit blast radius.

## When to use it

Use AsyncSSH when you're writing Python that has to talk to many machines or network devices over SSH and you need structured results: monitoring and inventory scripts, deploy tooling, chat-ops bots, test harnesses that drive remote machines, or a service that exposes SSH itself (it can be the server too, as the example shows).

If you want declarative configuration ("make sure nginx is installed and running on these hosts") rather than code, a configuration-management tool is a better fit than a custom script.

## Alternatives

| Option | Choose it when |
| --- | --- |
| Ansible | Declarative, repeatable configuration across a fleet, with inventory and many modules |
| Paramiko | Synchronous SSH in Python; mature and common in older code |
| Fabric | Simple task scripts over SSH, built on Paramiko |
| Netmiko or Scrapli | Network devices (switches, routers) with vendor-specific prompts |
| `ssh` via `subprocess` | One or two hosts, your existing SSH config and agent, no dependency |

## Check yourself

<details class="check">
<summary>Why does run_on_host return a tuple for every outcome instead of letting exceptions propagate?</summary>
<p>With gather, one raised exception would cancel the batch or hide the other results. Returning a status for every host, including timeouts and connection failures, lets the report show all of them.</p>
</details>

<details class="check">
<summary>systemctl is-active nginx printed "inactive" on host2. Why check exit_status as well?</summary>
<p>The exit status is the contract: 0 means active, non-zero means not. Output text can change between versions or languages, and some tools print to stderr while succeeding.</p>
</details>

<details class="check">
<summary>The last connection failed with "Host key is not trusted". What would known_hosts=None have done, and why is that dangerous?</summary>
<p>It would have connected without checking the key. Anyone able to intercept the connection could then pose as the server and receive your commands, files and credentials.</p>
</details>
