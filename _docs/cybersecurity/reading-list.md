---
title: Standards and field guides
kind: list
description: Primary sources for checking an implementation, choosing controls and planning the next exercise.
---

Start with the question left open by your lab. Record the edition or publication date you used, the section that applies and one test you can repeat. Standards and vendor settings change. An exercise's thresholds are local assumptions.

## Building a security programme

- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework) organises outcomes across six functions. For [Harbor's programme](/cybersecurity/response/programme/) write a current state and a desired state for one outcome. Specify who will demonstrate the difference.
- [CIS Controls](https://www.cisecurity.org/controls) gives prioritised safeguards. Start with inventory, account management and data recovery. Compare the evidence an operator can produce with what the policy promises.
- [NIST SP 800-207, Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final) separates access decisions from enforcement. Draw both for a remote supplier whose device loses its managed status.

## Identity, email and encryption

- [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) covers authenticators, recovery and sessions. Read the recovery requirements alongside the [lost phone exercise](/cybersecurity/identity/sign-in/).
- [OAuth 2.0 Security Best Current Practice, RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) explains current client, authorisation server and token protections. Follow one grant through issue, use and revocation.
- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) gives implementation guidance for maintained password storage libraries. Check resource settings and the migration path before changing a deployed verifier.
- [TLS service identity, RFC 9525](https://www.rfc-editor.org/rfc/rfc9525.html) explains reference identifiers and matching. Rework the [certificate table](/cybersecurity/networks/trust/) with two service names.
- [NIST SP 800-177 Rev. 1, Trustworthy Email](https://csrc.nist.gov/pubs/sp/800/177/r1/final) puts mail authentication and transport controls together. Draw which part of the [payment request](/cybersecurity/identity/messages/) each protects.

## Building and shipping software

- [OWASP Application Security Verification Standard](https://owasp.org/www-project-application-security-verification-standard/) supplies requirements for verification. Turn one access-control requirement into positive and negative tests for [the receipt handler](/cybersecurity/software/api/).
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) covers implementation details for sessions, query parameters, output encoding, file handling, secrets and logging. Use the sheet for the exact interpreter and framework involved.
- [Kubernetes security checklist](https://kubernetes.io/docs/concepts/security/security-checklist/) connects workload settings to cluster controls. Identify which checks cannot be inferred from the [Pod fragment](/cybersecurity/platform/containers/).
- [SLSA specifications](https://slsa.dev/spec/) define software supply-chain assurances. Compare the subject digest, builder and inputs with the [release review](/cybersecurity/platform/releases/).

## Investigations and recovery

- [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) is one input to [patch prioritisation](/cybersecurity/endpoints/patches/). Confirm affected builds and mitigations with the vendor.
- [MITRE ATT&CK](https://attack.mitre.org/) provides common names for observed behaviours. For one behaviour, list the record, missing-data test and response decision needed to claim detection coverage.
- [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) connects incident response to risk management. Compare preparation, escalation and lessons learned with the [first fifteen minutes](/cybersecurity/response/triage/).
- [CISA StopRansomware Guide](https://www.cisa.gov/stopransomware/ransomware-guide) provides prevention and response checklists. Use the recovery guidance to plan an isolated restore with business owners.

For protocol originals and deeper command walkthroughs, continue with the [networking reading list](/networking/reading-list/) and [tool reference](/networking/tools/reference/).
