#!/usr/bin/env bash
# Boot check for self-host-odoo-community: up, wait for health, show URL, (optional) down. Needs docker + a .env with the env NAMES filled.
# Not run by `lp pack check` (it needs a running docker daemon and pulls images); run it by hand and record evidence.
set -euo pipefail
cd "$(dirname "$0")"
docker compose --env-file "${ENV_FILE:-.env}" up -d
for i in $(seq 1 60); do
  if curl -fsS -o /dev/null "http://127.0.0.1:8069/web/health"; then echo "BOOT OK http://127.0.0.1:8069/web/health"; break; fi; sleep 5
done
docker compose ps
[ "${DOWN:-0}" = "1" ] && docker compose down || true
