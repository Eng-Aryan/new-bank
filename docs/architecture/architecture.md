# Milestone 2: Architecture

## 1. Overview
A three-tier web application: React single-page client, Node.js/Express REST API, MongoDB 7 replica set, all run with Docker Compose. In production a Caddy proxy terminates TLS 1.3.

## 2. Components
![Components](diagram-1-components.png)

| Component | Responsibility | Code |
|---|---|---|
| Caddy | HTTPS, certificate renewal, HTTP to HTTPS redirect, HSTS | `src/caddy/`, `src/docker-compose.prod.yml` |
| nginx | Serves the React build, proxies `/api`, security headers | `src/client/` |
| Express API | Authentication, business rules, ledger | `src/server/` |
| MongoDB | Data; replica set is needed for multi-document transactions | `src/docker-compose.yml` |
| Backup job | Encrypted dump every 6 hours, 14-day retention | `src/backup/` |

## 3. Deployment
![Deployment](diagram-2-deployment.png)

GitHub Actions checks pull requests. Jenkins runs the security gates, staging and (after manual approval) `src/ansible/deploy.yml`.

## 4. Data model
![Data model](diagram-3-data-model.png)

Money is stored as integer cents. The `Txn` collection is an append-only, hash-chained ledger.

## 5. Key decisions
| Decision | Reason | Trade-off |
|---|---|---|
| MongoDB transactions | Money moves all-or-nothing | Needs a replica set |
| JWT in an HttpOnly, SameSite=Strict cookie | Not readable by scripts; limits CSRF | Cannot be revoked before it expires (30 min) |
| TOTP mandatory, passkey optional | SR-1.3 | Lost device needs a manual reset |
| TLS in a separate proxy | Certificates automated, app code unchanged | One more container |
| Single server | Simple and cheap for a course project | No high availability; 99.9 % uptime is not proven |

## 6. Run and deploy
Local: `cd src && cp .env.example .env` (fill in secrets), `docker compose up -d --build`, open http://localhost:8000.

Local HTTPS test: `DOMAIN=localhost` in `.env`, then `docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d --build`, open https://localhost (self-signed warning is expected).

Production: point a domain at the server, open ports 22/80/443, edit `src/ansible/inventory.ini`, then `ansible-playbook -i src/ansible/inventory.ini src/ansible/deploy.yml --private-key key.pem`.

Jenkins needs: tool `node20` (20.19 or newer) and secret-text credentials `banking-mongo-password`, `banking-mern-jwt-secret`, `banking-enc-key` (64 hex characters), `banking-backup-passphrase`.

Keep a safe copy of the server's `.env`: without `ENC_KEY` encrypted fields cannot be read, and without `BACKUP_PASSPHRASE` backups cannot be restored.
