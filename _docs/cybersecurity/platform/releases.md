---
title: "Can we trust this release?"
kind: playbook
description: "Follow one dependency through a build and deployment. Verify provenance, separate duties and practise a rollback after a supplier warning."
level: Intermediate
time: 18 min
prereqs:
  - /cybersecurity/endpoints/patches/
  - /cybersecurity/platform/secrets/
next:
  - /cybersecurity/detection/telemetry/
---

## The situation

A supplier says version 3 of a receipt library must be withdrawn. The source repository lists version 4. Yesterday's invoice worker was built two months ago. Which version handled a customer's request this morning?

## The way through

### Trace backwards from the running bytes

A **software supply chain** includes source, dependencies, build tools, workers, packaging and distribution. A build artifact is a produced file or image. Give every release a digest of its actual bytes. A tag such as *stable* can be moved. Two hosts showing the same tag may run different bytes.

A **software bill of materials** (SBOM) lists components in an artifact. **Provenance** records how the artifact was produced, including source revision and builder identity. Use signed records tied to the artifact digest. Verify the signature using a trusted identity and policy independent of the artifact's own claims.

| Running job | Tag | Digest label | Component recorded in SBOM | Provenance |
| --- | --- | --- | --- | --- |
| shop | stable | D8 | receipt 4 | reviewed release builder |
| invoice | stable | D7 | receipt 3 | reviewed release builder |
| test | trial | D9 | receipt 4 | unknown builder |
| archive | old | D6 | unknown | record absent |

D7 needs action despite good provenance. D9 cannot be promoted solely because its component is current. D6 needs evidence, with precautions based on exposure. D8 passes these two checks only. A signature establishes who vouched for bytes and cannot establish that the contents are harmless.

### Build an admission decision

In this exercise the inventory must supply an integer. The only reviewed versions are 3 (withdrawn) and 4 (accepted). A missing or unrecognised value needs review. The presence of a record alone tells us nothing about its quality.

```python
def decide(digest, versions, verified):
    if digest not in verified:
        return "hold provenance"
    version = versions.get(digest)
    if type(version) is not int or version not in (3, 4):
        return "hold inventory"
    if version == 3:
        return "withdraw"
    return "passes these checks"

if __name__ == "__main__":
    versions = {"D7": 3, "D8": 4, "D9": 4}
    for digest in ("D6", "D7", "D8", "D9", "D10"):
        print(digest, decide(digest, versions, {"D7", "D8", "D10"}))

    for uncertain in (None, "unknown", "3", 4.0, 5):
        assert decide("D", {"D": uncertain}, {"D"}) == "hold inventory"
    assert decide("D", {}, {"D"}) == "hold inventory"
    assert decide("D7", versions, {"D7"}) == "withdraw"
    assert decide("D8", versions, {"D8"}) == "passes these checks"
    assert decide("D9", versions, set()) == "hold provenance"
```

Try replacing the integer 3 with the text `"3"` for D7. The result changes from withdrawal to an inventory hold. Neither permits deployment. In a real pipeline validate the supplier’s schema and normalise versions with the appropriate package tooling before evaluating policy.

D6 and D9 lack acceptable provenance. D10 has verified provenance and no component record. D7 is withdrawn and D8 passes. The set represents verification already performed by trusted tooling. A deployment must validate the actual digest, signature, issuer, expected build identity, source revision and policy. Never trust a boolean supplied by the uploader.

### Protect the path forward

Require reviewed changes to source and build definitions. Pin dependencies and verify locked sources, including indirect dependencies. Build in a clean environment. Keep untrusted contributions away from publishing credentials. Produce an SBOM from the built artifact, bind it to the digest and sign through a protected release identity. Promote the same verified bytes through staging and production.

When a warning arrives, query running digests, stop promotion of affected versions, restrict the dangerous feature, rebuild and verify the replacement. Replay representative invoice jobs with dummy data. Watch errors and customer-facing results before widening rollout. Identify a known-safe compatible fallback. A rollback to D7 restores the withdrawn component.

If the builder itself is suspect, stop its signing authority and investigate artifacts since the last trusted build. Rebuild from reviewed inputs using independent infrastructure. A fresh signature from the same suspect builder adds little confidence.

## Practise

A deployment record says D8, but one long-lived worker reports D7. Design the test that would have caught it before declaring success.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Enumerate all active and scheduled workers, including idle replicas, and compare actual loaded image digests with approved deployment state. Trigger a harmless invoice job and correlate request ID to worker and digest. Replace the stale worker and check that the autoscaling template cannot recreate it.

</details>

A signed SBOM lists version 4 but is attached to D7 while its signed subject is D8. Which fact wins?

<details class="check" markdown="1">
<summary>Compare your work</summary>

The subject mismatch makes it unusable for D7. Hold D7 and obtain a verified inventory generated for those bytes. A valid signature on a statement about someone else is irrelevant.

</details>

## Check yourself

{% include drill.html id="harbor-releases" %}
