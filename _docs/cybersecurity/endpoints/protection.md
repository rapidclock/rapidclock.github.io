---
title: "Protect copies, keys and records"
kind: playbook
description: "Choose between hashing, signatures and encryption, follow data through its lifetime and practise checking a backup against a trusted manifest."
level: Intermediate
time: 18 min
prereqs:
  - /cybersecurity/networks/trust/
  - /cybersecurity/identity/permissions/
next:
  - /cybersecurity/software/browser/
---

## The situation

Harbor encrypts customer records. A support spreadsheet contains 3,000 home addresses, and a backup sits beside the laptop that can open it. Which copy does the encryption promise actually cover?

## The way through

### Walk the lifetime of one address

Draw checkout, order store, shipping label, support export, logs and backup. Put the purpose and last needed day beside each. A shipping label needs a full address. A report counting sales by region may only need a region code. **Data minimisation** removes information before a new copy is made. It works even if a later control fails.

Classify each copy by consequence, choose who can read it, set a retention rule and record exceptions such as a legal hold. A deletion request needs an owner who can locate derived copies. When backups must age out, restrict access and record deletions to reapply after a restore.

### Pick the right property

| Question | Mechanism | Needed assumption |
| --- | --- | --- |
| Did these bytes change? | Compare a cryptographic hash with a trusted reference | The reference was protected separately |
| Did the release authority approve these bytes? | Verify a digital signature | The verification key belongs to that authority |
| Should only members of this service read a stored object and detect tampering? | Authenticated encryption through a maintained library | Key access and the library's nonce requirements are enforced |
| Should two services with a shared secret detect changes? | A message authentication code such as HMAC | Either holder could have produced it |

A **hash** is a fixed-size fingerprint of bytes. It does not hide predictable data. A **digital signature** is made with a private key and checked with the corresponding public key. Encryption protects confidentiality. **Authenticated encryption** also detects modification under a key. A nonce is a value used per encryption, with strict uniqueness requirements for many schemes. Let supported libraries and managed services handle the details. Never design a new scheme for customer data.

### Verify an actual copy

```python
from hashlib import sha256

def digest(data):
    return sha256(data).hexdigest()

if __name__ == "__main__":
    original = b"R4,45\nR9,30\n"
    trusted = digest(original)
    for copy in (original, b"R4,45\nR9,31\n", original.rstrip()):
        print(len(copy), digest(copy) == trusted)
```

The `b` prefix tells Python to use bytes. The byte strings give exact contents including newline characters. Expect `12 True`, `12 False`, `11 False`. A same-size edit changes the digest. Removing the trailing newline changes it too. The result says nothing about intent. In real recovery keep a signed manifest, a list of expected paths and digests, under separate administration. Generating both the reference and the copy from the same suspect store proves very little.

### Draw the key boundary

With **envelope encryption**, a service encrypts a file with a data key. A key management service protects that key with another key. Store the wrapped data key alongside the ciphertext. Keep authority to unwrap separate from storage administration. An operator who can copy encrypted files should not automatically have permission to decrypt them.

Log unwrap decisions by service identity and purpose. Alert on unexpected identities, new regions and unusual volume. Test denied reads and a legitimate restore. Rotation can rewrap data keys under a new management key. If a plaintext data key escaped, rewrapping it cannot make the old copy secret. Plan new keys and re-encryption, investigate prior reads and retain protected recovery access until migration is verified.

### Passwords have a different job

A site normally needs to check a password without recovering it. Use the authentication framework's maintained password storage function, such as Argon2id with a unique random salt and suitable resource settings following current guidance. A salt separates accounts even if they chose the same password. A fast general file digest is inappropriate here. Use the framework's verification and upgrade paths and keep secrets out of support logs.

## Practise

A storage operator downloads an encrypted backup. A minute later a service account unwraps a key. What do you need before calling this a disclosure?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Correlate object version, key identifier, service identity, request context, policy and destination. A scheduled restore may explain both. An unwrap proves a key operation, while delivery of plaintext needs further evidence. Protect the relevant audit history, constrain unexpected decrypt permissions and escalate credible exposure without waiting for perfect certainty.

</details>

Delete one file from a three-file restore. Every remaining digest matches. Did your verification cover completeness?

<details class="check" markdown="1">
<summary>Compare your work</summary>

No. Compare the set of restored paths with the trusted manifest before comparing their digests. Also check ownership and application-level totals. A missing refunds table can leave a valid orders file and an unusable shop.

</details>

## Check yourself

{% include drill.html id="harbor-protection" %}
