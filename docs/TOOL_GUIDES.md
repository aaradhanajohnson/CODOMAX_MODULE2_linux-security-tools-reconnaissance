# Security tool guides

All exercises below are limited to the local OWASP Juice Shop lab and your own computer.

## 1. Nmap — local service identification

**Purpose:** Discover whether the local training web service is listening and identify its service response.

1. Start the lab using `docker compose up -d`.
2. Confirm `http://127.0.0.1:3000` opens.
3. Install Nmap from the official Nmap download page.
4. Run:

   ```bash
   bash scripts/nmap_local_lab.sh
   ```

5. Read `reports/nmap_local_lab.txt`.

**Record:** target (`127.0.0.1`), port (`3000`), state, service identification, date, and whether the result matches expectations.

## 2. Wireshark — inspect your own browser traffic

**Purpose:** Learn how packets and protocols appear in a capture.

1. Install Wireshark from its official website.
2. Start Juice Shop locally.
3. Start a capture on the loopback interface (`lo`, `lo0`, or the loopback capture interface available on your OS). If loopback capture is unavailable, do not switch to capturing unrelated networks; use a supported local capture method or ask your supervisor.
4. In your browser, visit `http://127.0.0.1:3000`.
5. Stop the capture after generating a small amount of traffic.
6. Try the display filter:

   ```text
   tcp.port == 3000
   ```

7. Select a packet and inspect the Ethernet/loopback, IP, TCP, and HTTP layers where decoded.

**Record:** interface, filter, observed protocols, source/destination (redact as needed), and what the packet layers show. HTTP in this local training lab is not encrypted; never use real credentials.

## 3. Burp Suite Community Edition — local proxy basics

**Purpose:** Understand how an intercepting proxy displays browser requests and responses.

1. Install Burp Suite Community Edition from PortSwigger's official website.
2. Open Burp and use its built-in temporary browser.
3. Confirm the proxy listener is configured for local use (commonly `127.0.0.1:8080`).
4. Browse only to `http://127.0.0.1:3000` in the Burp browser.
5. Observe a request in **Proxy > HTTP history**.
6. Forward or drop requests only as needed for this local exercise.
7. Do not configure your everyday browser to proxy all traffic unless you understand the setting and have permission.

**Record:** proxy listener, local URL, one request method/path, response status, and a brief explanation of request and response.

## 4. OWASP ZAP — baseline scan of the local lab

**Purpose:** Learn how a web security scanner reports passive observations and common web configuration issues.

1. Install OWASP ZAP from its official website.
2. Start Juice Shop and confirm it is reachable at `http://127.0.0.1:3000`.
3. Open ZAP and choose the automated scan / quick start workflow available in your version.
4. Enter exactly `http://127.0.0.1:3000` as the target.
5. Run a **baseline/passive-oriented** assessment for this beginner exercise. Do not use attack modes or change the target.
6. Review the alerts and their evidence. Treat alerts as leads to investigate, not proof of exploitable vulnerabilities.
7. Export or capture a report for your lab record, removing sensitive data before sharing.

**Record:** ZAP version, exact local target, scan type, duration, alert categories, and one example recommendation. Note that intentionally vulnerable training applications may produce many findings.

## Official tool websites

- Nmap: https://nmap.org/
- Wireshark: https://www.wireshark.org/
- Burp Suite: https://portswigger.net/burp
- OWASP ZAP: https://www.zaproxy.org/
- OWASP Juice Shop: https://owasp.org/www-project-juice-shop/
