---
title: "What a browser sends"
kind: playbook
description: "Follow a cookie into a state-changing request. Decide when to require proof of intent and what a browser sharing policy really allows."
level: Intermediate
time: 16 min
prereqs:
  - /cybersecurity/identity/sessions/
  - /cybersecurity/networks/trust/
  - /cybersecurity/foundations/first-program/
next:
  - /cybersecurity/software/inputs/
---

## The situation

Lea signs in to the shop and leaves a tab open. Later the server receives a delivery address change carrying her cookie. Lea never saw the shop's confirmation screen. What question did the server forget to ask?

## The way through

### Separate three decisions

An **origin** is a scheme, host and port together. Put `https://shop.harbor.example` at the centre of a drawing. Its default HTTPS port is 443. A page on `https://help.harbor.example` shares a parent domain but has a different origin. A page on port 8443 has a different origin too.

The browser's same-origin policy restricts one page reading another origin's data. Some cross-origin requests can still be sent, including form submissions. Cookie delivery follows additional rules involving the destination, cookie attributes and site context. A different origin can even belong to the same site. The word *site* here usually groups a scheme with a registrable domain.

Draw three gates, *will the browser send a request*, *will the server perform the action* and *can the calling page read the reply*. Closing the third gate after the server changes an address is too late. **Cross-site request forgery** (CSRF) is the risk that a browser's existing authority is used for an unintended action.

### Give the server an independent check

Start with state changes on POST or another appropriate non-read operation. Keep GET safe to follow. Use the framework's CSRF protection for cookie-authenticated writes. A typical design puts an unpredictable value associated with the session in the intended form, then checks it when the form returns. A browser attaching cookies automatically does not automatically supply that separate value.

Validate the expected Origin against a configured list, with a deliberate policy for clients that lack it. Restrict cookies to the intended host, set Secure for HTTPS, HttpOnly to limit script access, and an appropriate SameSite policy to restrict cross-site sending. SameSite=Strict can interrupt legitimate navigation from email. Test actual journeys. Require a fresh confirmation for high-impact changes such as payout details.

**CORS** lets a server tell browsers which other origins may read responses. Credentialed sharing requires a specific trusted origin and appropriate credential settings. For some requests the browser asks permission with a preflight first. A valid CORS configuration still leaves the server responsible for authorising every operation.

### Run the review as a decision table

This policy for a single browser form requires an authenticated session, matching origin, valid form token and an address belonging to the account. Treat every missing input as false in this exercise.

```python
def change(session, origin, token, owns):
    if not session:
        return "sign in"
    if not origin or not token:
        return "intent refused"
    if not owns:
        return "access refused"
    return "save"

if __name__ == "__main__":
    fields = ["session", "origin", "token", "owns"]
    for i, field in enumerate(fields):
        checks = [True] * 4
        checks[i] = False
        print(field, change(*checks))
    assert change(True, True, True, True) == "save"
```

Start from four true values. Each trip around the loop turns one off. Read the outcomes in order, *sign in*, *intent refused*, *intent refused*, *access refused*. The program models results from trusted framework checks. A browser must never be allowed to submit these booleans as proof.

Log a reason category, request ID and outcome without recording form tokens or full addresses. Compare sudden refusals with releases and browser changes before interpreting them as hostile activity.

## Practise

A help portal needs read-only access to stock counts. A developer proposes sharing all credentialed shop responses with every sibling domain. Design the smaller permission.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Use a dedicated read-only stock endpoint that returns only the needed fields. If cross-origin sharing is required, allow the exact help origin there. Avoid credentials for public stock data. Verify the help page can read stock while an unrelated page cannot read customer data. Test server-side denials with unauthorised identities independently of browser policy.

</details>

Every legitimate form fails after sign-in rotates the session. Which two records would help? What do you fix?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Compare session rotation time and form issuance time using non-secret correlation IDs. A form tied to the previous session may be stale. Refresh it after authentication and preserve unsent input safely. Keep validation in place and retest the signed-out, stale and fresh paths.

</details>

## Check yourself

{% include drill.html id="harbor-browser" %}
