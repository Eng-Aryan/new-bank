# src

Application code for the Secure Web-Based Banking System (Node.js + Express + MongoDB API, React web client, Docker deployment).

| Folder / file | Contents |
|---|---|
| `server/` | REST API: `routes/` (HTTP), `services/` (business rules, ledger, TOTP, encryption, e-mail), `models/` (MongoDB), `middleware/`, `config/` |
| `client/` | React web application (Vite) |
| `backup/` | Encrypted MongoDB backup and restore scripts |
| `ansible/`, `jenkinsfile`, `prometheus.yml`, `dockerfile.prometheus` | Deployment, CI/CD and monitoring |
| `docker-compose.yml`, `.env.example` | Runs MongoDB (replica set), API, client and backups |

## Run it

```bash
cd src
cp .env.example .env        # then fill in every empty secret: openssl rand -hex 32
docker compose up -d --build
```

* Web application: http://localhost:8000
* API health check: http://localhost:5000/api/health

Without `SMTP_HOST` in `.env`, the password-reset link is printed in `docker compose logs server`.

## HTTPS / production

See [`docs/architecture/architecture.md`](../docs/architecture/architecture.md), section 6.

## Run the tests

```bash
cd src/server
npm install
npm test        # runs tests/unit (49 tests, no database needed)
```

Requirement-to-code mapping: [`docs/requirements-traceability.md`](../docs/requirements-traceability.md).
