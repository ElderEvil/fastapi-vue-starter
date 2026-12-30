#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

bash scripts/start-db.sh

# Give each server its own process group so Ctrl+C also stops its workers.
set -m
servers=()
stop_servers() {
    for pid in "${servers[@]}"; do
        kill -TERM -- "-$pid" 2>/dev/null || true
    done
    wait
}
trap stop_servers EXIT
trap 'exit 130' INT
trap 'exit 143' TERM HUP

if [[ "$(curl -fsS --max-time 2 http://127.0.0.1:8000/api/v1/utils/health-check/ 2>/dev/null || true)" == true ]]; then
    echo "Reusing the API on port 8000."
else
    (cd backend && exec uv run fastapi dev) &
    servers+=("$!")
fi

pnpm dev &
servers+=("$!")
wait -n
