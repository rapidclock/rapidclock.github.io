---
title: "whois: Whose Address Is This?"
description: Every address and every domain has an entry in a public register. Learn to find the owner, the network and the person to complain to, and to notice in time when your own domain is about to run out.
kind: tool
tool: whois
level: Beginner
time: 15 min
prereqs:
  - /networking/ip/bgp/
  - /networking/services/dns-in-practice/
next:
  - /networking/tools/openssl/
  - /networking/diagnosis/map-a-network/
---

## What it is for

Somebody from 203.0.113.77 has tried 40,000 passwords on your server tonight. Who is that? Or: your trace ends at a router called 198.51.100.2. Which company do you call? Or: the web site is gone, the mail is gone, and the name server says that the domain does not exist. It did yesterday.

No packet can answer these questions. They are about **contracts**. Every address on the internet has been given to an organisation, and every domain has been rented by somebody. This is written down in public registers, and `whois` reads them.

It is a telephone book. It measures nothing. An entry can be out of date, and it names the company and not the person at the keyboard. But it tells you whom to write to, and that is often all you need.

## Your first run

The lab's addresses are reserved for examples, so nobody has rented them. This answer is therefore **made up**, for our invented company, in the form in which the European register writes it:

{% capture out %}

```text
$ whois 203.0.113.2
[[inetnum]]:        203.0.113.0 - 203.0.113.7
[[netname]]:        HARBOR-OFFICE
country:        [[NL]]
org:            ORG-HL1-EXAMPLE
descr:          Harbor Logistics, office line
status:         [[ASSIGNED PA]]
mnt-by:         ISP1-MNT

route:          [[203.0.112.0/22]]
origin:         [[AS64501]]

% Abuse contact for '203.0.113.0 - 203.0.113.7' is '[[abuse@isp1.example]]'
```

{% endcapture %}
{% capture notes %}

1. The range to which this address belongs. Here there are eight addresses, so it is a small customer with a line of its own. A range of 65,000 would be a provider or a cloud.
2. A short name that the owner has chosen.
3. A country that the owner has entered: the head office, the data centre or the customer. It has never been laid down which one is meant. So it does not tell you where the machine is.
4. Rented from a provider, not owned.
5. The range that is announced to the rest of the internet. It is larger, because the provider announces all its customers together.
6. The [network](/networking/ip/bgp/) that announces it. With this number you find the provider.
7. **The address for complaints.** There is one for almost every range.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

There are five registers, one for each large part of the world, and each writes in its own way. In North America the first line is called `NetRange` instead of `inetnum`, and `OrgName` instead of `org`. After three or four answers, you find your way around.

## Level by level

### Level 1: Addresses

`whois` guesses which register is responsible, and asks it. With `--verbose`, the Linux version tells you whom it asks:

```text
$ whois --verbose 192.0.2.80
Using server whois.arin.net.
Query string: "n + 192.0.2.80"
```

Most of the time, you want one of three lines out of a hundred:

```text
whois 203.0.113.77 | grep -iE 'orgname|org-name|netname|descr'    who?
whois 203.0.113.77 | grep -iE 'netrange|inetnum|cidr'             which range?
whois 203.0.113.77 | grep -i abuse                                to whom do I complain?
```

If a cloud provider is behind it, you do not learn who has rented the machine. But the provider knows. Send the time (with the time zone), the address and a few lines from your log to its abuse address. It often helps.

### Level 2: Which network?

The registers say to whom the address was **given**. A different question is who **announces** it right now, and it is usually the more useful one when you look for faults. A free service answers it in one line:

```text
whois -h whois.cymru.com ' -v 203.0.113.77'
```

It gives you the number of the network, the announced range, the country, and the name. (`-h` means: ask this server.) With this, you can translate a whole [traceroute](/networking/tools/traceroute/) into names of companies: "my provider, then a large carrier, and the last two are the cloud". The border at which the names change is where the responsibility changes.

If you have the number of a network, `whois AS64501` tells you who it is. Many write there how they can be reached when something is broken.

### Level 3: Domains

```text
whois harbor.example | grep -iE 'registrar:|expiry|name server|status'
```

There are four things worth reading:

| Line | What it tells you |
| --- | --- |
| `Registrar` | With which company the domain was registered. That is where it is paid for and changed |
| `Registry Expiry Date` | **Until when.** If nobody has paid, everything goes dark soon after this day. But for `.com` and many others, the register adds a year by itself on this day, and the registrar has 45 days to take it back. So a date in the next year does not prove that somebody has paid |
| `Name Server` | Who answers for this domain. Is it what you expect? |
| `Domain Status` | `clientTransferProhibited` is good: nobody can move it away. `clientHold`, `serverHold` or `pendingDelete` mean: it has been switched off |

Who owns it is usually not shown any more, for reasons of privacy.

Domains run out more often than you might think. The credit card has expired, and the reminders go to somebody who left the company. The signs: from one minute to the next **everything** is gone, web, mail, and all names. `dig` says `NXDOMAIN`, as if the name had never existed. Or all names suddenly lead to a page of the registrar that says "expired". (On the page about [DNS](/networking/services/dns/) you can practise a relative of this fault in the lab. There, the level above still knows the domain, but it points to a server that doesn't exist.) All your servers are running, and nobody has changed anything. Put this date into your monitoring, next to the certificates.

### Level 4: The successor

`whois` is more than forty years old, and its answers are plain text for people. Every register writes them in its own way. For programs there is now **RDAP**: the same data, over the web, as orderly JSON.

```text
curl -sL https://rdap.org/domain/example.com | jq -r '.events[] | "\(.eventAction)  \(.eventDate)"'
curl -sL https://rdap.org/ip/193.0.6.139 | jq -r '.name, .startAddress, .endAddress'
```

`rdap.org` knows which register is responsible and sends you there, and that is why `-L` is needed. (`jq` picks the parts out of the JSON. It is a package of its own.) For most endings that don't belong to a country, RDAP is the official way since January 2025, and some of the old servers are switched off, for example the one for `.info`. Then `whois` gets no answer, or it says `No whois server is known for this kind of object`. Only `.com`, `.name` and `.post` must keep both. So if `whois` finds nothing about a domain, try this before you conclude anything. For countries it can be the other way round: for `.de` or `.jp`, `rdap.org` knows no server, and `whois` is still the way.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| `No match`, `NOT FOUND` | Not registered. Or this server doesn't know | Typing mistake? Try RDAP |
| The date lies in the past, or it has just jumped by a year and nobody has paid | Expired | Renew it **today**. After some weeks, anybody can buy it |
| `clientHold`, `serverHold` | Switched off: by the registrar (`client`), or by the register itself (`server`) | Unpaid, or a dispute. Call the registrar in both cases |
| `pendingDelete` | It is about to become free | Usually too late |
| The name servers are not yours | Somebody has changed them | You? The provider? Or an attacker? |
| `PRIVATE-ADDRESS-…-RESERVED` | A private address | In your log, it comes from inside |
| `This network range is not allocated to APNIC` | You have asked the wrong register. Another one has given it to somebody | `whois -I` and the address: that begins at the top and finds the right one |
| Only the name of a cloud | Rented there | Its abuse address |
| `Query rate limit exceeded` | You have asked too often | Wait. For many addresses, use the service from Level 2 |

## What people get wrong

- **"The attack comes from the Netherlands."** The address belongs to a company there. The machine can be anywhere, and the attacker somewhere else again. It is probably the hijacked camera of somebody who has no idea.
- **"I block the whole country."** You also block your customers on holiday, and the attacker just takes another address.
- **"The owner shown there is the culprit."** Usually it is the provider, or a victim. Be friendly when you write.
- **"The domain is ours, it can't just disappear."** It is rented, year by year.

## Practise

<details class="check">
<summary>Look up your own public address. Whose name is there? How large is the range?</summary>
<p>You find your address on many web pages with the name "what is my IP". The name is that of your provider, with a large range, because it shares its addresses among its customers. If a company VPN is on, you see the company.</p>
</details>

<details class="check">
<summary>Make a traceroute to a large web site, and find out for three of the addresses to which network they belong. Where does the responsibility change?</summary>
<p>The first addresses are private or your provider's, and the last ones belong to the site or to its cloud. In between there is sometimes a large carrier. If there is none, the two are connected directly, and that is common today.</p>
</details>

<details class="check">
<summary>When does the domain of your employer run out? Who would get the reminder?</summary>
<p>The first is in the register. The second you have to ask. It is astonishing how often nobody knows.</p>
</details>

## Check yourself

<details class="check">
<summary>At 02:00, web, mail and all names of a company stop working at the same time. All servers are running, and can be reached by their addresses. What do you check first?</summary>
<p>Whether the domain still exists: <code>whois</code>, the date and the status. When everything that has a name stops at once, and everything with an address works, then the names themselves are gone.</p>
</details>

<details class="check">
<summary>An address in your log is 10.4.7.19. What does whois say, and what do you do?</summary>
<p>It says that this range is private. So the attacker is not on the internet. It is a machine in your own network, or behind your VPN. That is much more urgent than an attack from outside.</p>
</details>
