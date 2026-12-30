#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

# Reuse a standalone Podman database, including an existing PostgreSQL 18 setup.
standalone=fastapi-vue-db
if command -v podman >/dev/null && podman container exists "$standalone"; then
    podman start "$standalone"
    db_exec=(podman exec "$standalone")
else
    if command -v docker >/dev/null && docker compose version >/dev/null 2>&1; then
        compose=(docker compose)
    elif command -v podman >/dev/null && podman compose version >/dev/null 2>&1; then
        compose=(podman compose)
    else
        echo "Install Docker Compose or Podman Compose, or follow the standalone Podman setup in development.md." >&2
        exit 1
    fi
    "${compose[@]}" up -d --no-recreate db
    db_exec=("${compose[@]}" exec -T db)
fi

# A TCP check avoids the temporary socket-only server during initialization.
for attempt in {1..60}; do
    if "${db_exec[@]}" pg_isready -h 127.0.0.1 -U postgres -d app >/dev/null 2>&1; then
        echo "PostgreSQL is ready."
        exit 0
    fi
    sleep 1
done
echo "PostgreSQL did not become ready within 60 seconds. Check the database logs." >&2
exit 1
