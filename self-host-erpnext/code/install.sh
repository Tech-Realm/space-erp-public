#!/usr/bin/env bash
# ERPNext via the official frappe_docker trial stack (pwd.yml), pinned. Reuse by reference: we clone upstream, never vendor it.
set -euo pipefail
ERPNEXT_VERSION=v15.128.0
FRAPPE_DOCKER_REF="${FRAPPE_DOCKER_REF:?set FRAPPE_DOCKER_REF to a frappe_docker commit sha}"
DIR="${DIR:-$HOME/erpnext-frappe-docker}"
[ -d "$DIR/.git" ] || git clone https://github.com/frappe/frappe_docker "$DIR"
git -C "$DIR" fetch -q origin && git -C "$DIR" checkout -q "$FRAPPE_DOCKER_REF"
sed -i.bak -E "s#(frappe/erpnext:)v[0-9.]+#\1${ERPNEXT_VERSION}#g; s#- \"?8080:8080\"?#- \"127.0.0.1:8080:8080\"#" "$DIR/pwd.yml"
docker compose -f "$DIR/pwd.yml" up -d
echo "ERPNext ${ERPNEXT_VERSION} starting on http://127.0.0.1:8080 (site creation takes a few minutes)"
