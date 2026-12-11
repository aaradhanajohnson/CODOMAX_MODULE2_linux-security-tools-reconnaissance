# Reconnaissance notes

## What is reconnaissance?

Reconnaissance is the information-gathering phase of a security assessment. It helps an authorised tester understand the systems, services, and technologies in the agreed scope before deciding what to assess next.

## Passive reconnaissance

Passive reconnaissance gathers information without directly probing the target's systems. Examples can include reviewing public documentation, public DNS records, certificate transparency information, and information supplied by the organisation.

Even publicly available information should be collected and handled according to the engagement scope and applicable policies.

## Active reconnaissance

Active reconnaissance interacts with the target, for example by sending network requests or checking services. It can be logged and may affect systems. It requires explicit authorization and a clearly defined scope.

## DNS and domain information

Common DNS record types:

| Record | Purpose |
|---|---|
| A | Hostname to IPv4 address |
| AAAA | Hostname to IPv6 address |
| CNAME | Alias to another canonical name |
| MX | Mail exchange server |
| NS | Authoritative name server |
| TXT | Text data, including domain verification and email-policy records |

For this local lab, inspect only the lab hostname `127.0.0.1` / local application. The Python script demonstrates basic name resolution and an HTTP request. Do not use it as a reason to investigate unrelated domains.

## Network enumeration

Network enumeration identifies reachable hosts, ports, and services within an authorised scope. In this project, Nmap is deliberately restricted to `127.0.0.1:3000`.

A port being open is not proof of a vulnerability. Confirm what service is expected, understand why it is listening, and document evidence without making unsupported claims.
