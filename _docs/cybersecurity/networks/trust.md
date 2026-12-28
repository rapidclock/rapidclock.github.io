---
title: "DNS, TLS and the wrong shop"
kind: playbook
description: "Separate name resolution, peer verification and data protection. Work out exactly why one client rejects a certificate."
level: Intermediate
time: 16 min
prereqs:
  - /cybersecurity/networks/paths/
next:
  - /cybersecurity/networks/capacity/
---

## The situation

A new shop endpoint passes a health check by number. Customers typing web.harbor.example see a warning. The operator says, "The connection is encrypted, so the address doesn't matter." Would you send a home address?

## The way through

### A private conversation with whom?

**DNS** translates names into records such as addresses. The browser connects to an address. **TLS** protects the conversation and, when verified correctly, authenticates the service for the requested name. Encryption alone could give you a wonderfully private conversation with the wrong person.

A **certificate** binds a public key to names under an issuer's signature. The client checks a chain to a locally trusted authority, acceptable use, time and the hostname against the certificate's permitted names. The server must demonstrate possession of the matching private key in the handshake. The two parties derive temporary traffic keys. Authenticated encryption protects records from reading and undetected modification in transit. It cannot stop the receiving application from printing the contents in a log.

### Be the verifier

Assume the chain and key proof are good. The client asks for `web.harbor.example` on 12 June. Dates below are well away from midnight.

| Route | DNS answer | Certificate names | Valid dates | Result |
| --- | --- | --- | --- | --- |
| Old | 192.0.2.80 | web.harbor.example | 1–30 June | pass |
| New | 192.0.2.81 | preview.harbor.example | 1–30 June | name failure |
| Staff | 192.0.2.80 | web.harbor.example | 1–30 June | fails on a laptop set to July |

The new endpoint could be the correct machine serving the wrong virtual site. The browser sends a name hint called SNI during the handshake so a shared server can select a certificate. Check the selected site and the deployed certificate at each endpoint. On the staff laptop compare its clock with a trusted source before changing the server.

### Run the same checks in the practice network

The table's new address is fictional. For the actual Harbor lab use the [network setup](/networking/foundations/the-lab/) and its documented trust settings. On the lab laptop inspect the answer and the certificate presented for the intended name.

```bash
dig +short web.harbor.example
openssl s_client -connect 192.0.2.80:443 -servername web.harbor.example \
  -verify_hostname web.harbor.example -verify_return_error </dev/null
```

The first command asks the configured resolver. The second fixes the destination while retaining the name hint and verification target. Check the verification outcome as well as connection success. A missing lab authority can cause a chain error even for the correct name. Use only the lab's trusted authority as described in [OpenSSL](/networking/tools/openssl/). Never accept an unknown certificate merely because it came from the failing connection.

### Find the unprotected stretch

Draw `browser → load balancer → shop`. If TLS ends at the balancer, it sees plaintext. Verify the second connection independently, restrict who can reach the shop and monitor certificate renewal at every listener. Use managed renewal with early expiry alerts and a staged reload. Test new connections from multiple routes and retain a valid rollback certificate. During DNS changes keep old endpoints safe until cached answers age out.

DNSSEC can authenticate signed DNS data to a validating resolver. An encrypted DNS transport protects the hop to the resolver. Neither decides whether the application is safe. Explore [DNS](/networking/services/dns/), [TLS](/networking/services/tls/) and [certificates](/networking/services/certificates/) for those mechanics.

Rehearse a DNS change with [dig](/networking/tools/dig/) and use [curl](/networking/tools/curl/) to test a specific address while keeping the hostname check.

## Practise

A certificate covers only *.harbor.example. Test web.harbor.example, harbor.example and a.web.harbor.example. The service team proposes adding every hostname to one certificate.

<details class="check" markdown="1">
<summary>Compare your work</summary>

The usual single-label wildcard matches web only. It covers neither the bare parent nor two labels. Give separate services appropriately scoped certificates with independent keys and renewal monitoring. Sharing one private key makes an incident on any holder affect every covered service.

</details>

The warning affects only one office after a renewal. Make a test plan without bypassing verification.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Compare its DNS answers, device clocks, trust settings, presented chain and any authorised inspection proxy against a working office. A missing intermediate can affect clients differently. Check which endpoint each office reached before rolling back every server. Preserve unexpected issuer details and escalate unexplained substitution.

</details>

## Check yourself

{% include drill.html id="harbor-trust" %}
