---
title: "A safer workstation"
kind: playbook
description: "Build a baseline for Linux, Windows and macOS. Rehearse file permissions and find the difference between a protected file and a protected directory."
level: Intermediate
time: 16 min
prereqs:
  - /cybersecurity/identity/permissions/
  - /cybersecurity/foundations/inventory/
  - /cybersecurity/foundations/first-program/
next:
  - /cybersecurity/endpoints/processes/
---

## The situation

Mia works at a shared packing station. Her label file is marked read-only. Another worker still manages to replace what gets printed. What else besides the file controls that operation?

## The way through

### Ask the operating system two questions

An **endpoint** is a device such as a laptop, phone or workstation. Its operating system runs programs under identities and checks which objects those identities can use. The label program needs to read `jobs/today`. It must first follow a name inside `jobs` and then open the object it finds there. These can be separate permission decisions.

On a Unix-like system read a file mode as three groups of three after the leading type character. `-rw-r-----` gives the owner read and write, the owning group read and everyone else nothing. On a directory, read lists names, execute allows traversal and write together with traversal generally allows changing entries, subject to extra restrictions. Someone able to replace the name `today` can change what the next open sees without modifying the original file.

### Try it in a disposable directory

Run this Python exercise on Linux or macOS. It creates only temporary dummy files. On Windows work the arithmetic on paper and use the effective access view below.

```python
import os
import stat
import tempfile
from pathlib import Path

if __name__ == "__main__":
    if os.name != "posix":
        raise SystemExit("This exercise uses Unix permissions.")
    with tempfile.TemporaryDirectory() as folder:
        jobs = Path(folder)
        label = jobs / "today"
        label.write_text("blue")
        label.chmod(0o400)
        for item in (jobs, label):
            print(stat.filemode(item.stat().st_mode))
        replacement = jobs / "next"
        replacement.write_text("green")
        replacement.replace(label)
        print(label.read_text())
```

In a normal private temporary folder expect `drwx------`, `-r--------` and `green`. The leading d marks a directory. Python's `0o400` sets owner read only. You owned the directory and could rename another file over the entry. You never wrote into the blue file. The replacement has its own permissions.

Let a dedicated producer own the directory. Give the printing service traversal and only the read access it needs. Remove unneeded inherited write rights. Test with separate practice identities, since the owner can often change the mode. On Windows use a test folder's Properties → Security → Advanced → Effective Access. Compare *write data*, *delete* and *delete subfolders and files* on the parent. Also check network share permissions if the job arrives over a share.

### Build a baseline you can verify

In this track a host is a networked computer. A **baseline** records expected settings and how to check them. For a managed workstation start with a supported OS, automatic security updates, standard users, screen lock, disk encryption, host firewall, approved software and central event delivery. Keep recovery keys in a restricted independent store before changing encryption settings.

| Check on an authorised device | Linux | Windows | macOS |
| --- | --- | --- | --- |
| Current identity and groups | `id` | `whoami /groups` | `id` |
| OS release | `cat /etc/os-release` | `winver` | `sw_vers` |
| Storage protection clue | `lsblk -f` for encrypted volumes | Manage BitLocker or Device encryption | `fdesetup status` |
| Incoming network policy | Review active firewall manager with administrator | Windows Security → Firewall & network protection | System Settings → Network → Firewall |

A listed encrypted volume might cover only one disk. Check where the labels actually live. Disk encryption helps a lost powered-off laptop. A signed-in process can still read everything its account can. On shared stations use separate logins, rapid automatic locks and private print release.

Pilot one change, keep a rollback record and check that the print job and monitoring still work. Compare the baseline after updates. Exceptions need an owner and a date.

## Practise

A printer needs to read a known file but never list all jobs. On Unix choose a directory mode for an owner with full rights, a printer group with traversal only and everyone else excluded. Choose a file mode too.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Use `0710` for the directory, giving the group execute only, and `0640` on the file, giving the group read only. Check group membership, permissions on every parent directory and any additional access-control entries. A known filename remains accessible. Requiring the printer to guess a name gives no confidentiality if all files are readable by that group.

</details>

A packing tablet goes missing while unlocked. Which controls deserve immediate attention?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Identify the managed device, last check-in and data cached locally. Invoke authorised remote lock, revoke its sessions and evaluate exposure with the privacy team. Preserve administration records. A remote wipe can destroy evidence and may never reach an offline device, so use the incident owner's decision process.

</details>

## Check yourself

{% include drill.html id="harbor-hardening" %}
