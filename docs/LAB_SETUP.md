# Controlled lab setup

## Components

- Docker Compose runs OWASP Juice Shop as a deliberately vulnerable training target.
- The host port is bound to `127.0.0.1:3000`, making the application reachable from the same computer.
- Python performs one DNS resolution and one HTTP request to the URL you supply.
- Nmap checks one TCP port on the local loopback address.

## Setup steps

1. Install Docker Desktop (Windows/macOS) or Docker Engine and the Compose plugin (Linux).
2. Open a terminal in the repository folder.
3. Start the app:

   ```bash
   docker compose up -d
   ```

4. Check status:

   ```bash
   docker compose ps
   ```

5. Open `http://127.0.0.1:3000` in your browser.
6. When finished, stop the container:

   ```bash
   docker compose down
   ```

## Troubleshooting

- **Docker command not found:** Install Docker and ensure its service is running.
- **Port 3000 already in use:** Stop the other local service using that port. Do not expose the lab on a public interface.
- **Page does not load immediately:** The container may still be starting. Check `docker compose logs --tail=80 juice-shop`.
- **Nmap says closed:** Confirm the container is running and the local page loads.
- **Python script fails:** Confirm Python 3 is installed and use the exact local URL shown above.

## Reset

The training app may store state inside its container. To recreate the container:

```bash
docker compose down
docker compose up -d
```

Use `docker compose down -v` only if you intentionally want to remove associated volumes.
