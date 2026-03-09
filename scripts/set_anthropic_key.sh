#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
ENV_FILE="$ROOT_DIR/.env"

if [[ ! -f "$ENV_FILE" ]]; then
  cp "$ROOT_DIR/.env.example" "$ENV_FILE"
fi

read -rsp "Enter ANTHROPIC_API_KEY (input hidden): " ANTHROPIC_API_KEY
printf '\n'

if [[ -z "${ANTHROPIC_API_KEY}" ]]; then
  echo "No key provided. Aborting."
  exit 1
fi

if grep -q '^ANTHROPIC_API_KEY=' "$ENV_FILE"; then
  sed -i.bak 's#^ANTHROPIC_API_KEY=.*#ANTHROPIC_API_KEY='"$ANTHROPIC_API_KEY"'#' "$ENV_FILE"
else
  printf '\nANTHROPIC_API_KEY=%s\n' "$ANTHROPIC_API_KEY" >> "$ENV_FILE"
fi

chmod 600 "$ENV_FILE"
unset ANTHROPIC_API_KEY

echo "ANTHROPIC_API_KEY saved to $ENV_FILE"
echo "Restart services: docker compose up -d --build"
