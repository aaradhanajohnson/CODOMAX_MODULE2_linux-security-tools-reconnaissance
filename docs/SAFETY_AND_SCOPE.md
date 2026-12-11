# Safety, authorization, and scope

## Approved scope for this repository

- The OWASP Juice Shop container started by this repository.
- The loopback address `127.0.0.1`.
- TCP port `3000` for the included Nmap exercise.
- Your own browser and local machine for Wireshark and proxy exercises.

## Not in scope

- Public IP addresses or domains belonging to other people or organisations.
- College, employer, internship-provider, shared Wi-Fi, or public networks.
- Other devices on your LAN unless you have explicit written authorization.
- Credential attacks, exploitation, denial-of-service, stealth, persistence, or data extraction.

## Rules

1. Confirm the target and permission before every active test.
2. Keep the practice application bound to `127.0.0.1`.
3. Do not change the Nmap target or port range in the provided script for this exercise.
4. Do not upload captures containing passwords, session cookies, personal data, or private network details.
5. Stop the lab when finished with `docker compose down`.
6. If a tool shows unexpected traffic or a target outside scope, stop and ask your supervisor.
